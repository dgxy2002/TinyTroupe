"""Channel-based society runs: who can read what, news by stage, a cutoff, and forks from the cutoff.

A round: the stage's news reaches everyone (full news up to the cutoff stage, physical facts only after it), then
each channel in turn offers every speaker one turn, in an order that rotates by round. Before a turn the agent is
told which channel it is in and who can read it; whatever it says (TALK) reaches only that channel's speakers and
readers. Governments speak only after the cutoff; before it their real decisions are in the news.

Kept apart from the four-agent engine (simulation.py, runner.py) so no older scenario, cast or prompt hash changes.
"""

from __future__ import annotations

import hashlib
import json
import re
import time
from dataclasses import asdict
from datetime import datetime
from itertools import zip_longest
from pathlib import Path
from typing import Any

from tinytroupe.agent import TinyPerson
from tinytroupe.environment import TinyWorld

from ..scenario_presets.common import AgentPreset
from ..scenario_presets.haze_presets import _GUIDANCE
from ..simulation import _agent_persona, reset_simulation_state
from ..storage import (
    aggregate_resources,
    file_sha256,
    git_commit,
    read_json,
    utc_now,
    write_json_once,
    write_json_replace,
    write_text_once,
)
from .haze_society import SocietyPreset

SOCIETY_PROMPT_PATH = Path(__file__).resolve().parents[1] / "prompts" / "tiny_person_society.mustache"
CHECKPOINT_VERSION = 1
TRANSCRIPT_SCHEMA_VERSION = 1
START_TIME = "T20:00:00+08:00"


class ChannelWorld(TinyWorld):
    """Speech reaches only the members and readers of the channel the speaker is in."""

    def __init__(self, *args, channels: dict[str, dict], **kwargs):
        super().__init__(*args, **kwargs)
        self.channels = channels
        self.current_channel: str | None = None
        self.current_round = 0
        self.deliveries: list[dict[str, Any]] = []

    def audience(self, channel_id: str, source_name: str) -> list[str]:
        """Everyone who receives a line written here, hidden readers included."""

        channel = self.channels[channel_id]
        names = list(dict.fromkeys(channel["speakers"] + channel["readers"] + channel.get("hidden_readers", [])))
        return [name for name in names if name != source_name]

    def visible_audience(self, channel_id: str, source_name: str) -> list[str]:
        """Who the writer is told can read this: hidden readers (HS3: governments in national groups) left out."""

        hidden = set(self.channels[channel_id].get("hidden_readers", []))
        return [name for name in self.audience(channel_id, source_name) if name not in hidden]

    def _handle_talk(self, source_agent: TinyPerson, content: str, target: str):
        if self.current_channel is None:
            raise RuntimeError("TALK outside a channel turn")
        channel = self.channels[self.current_channel]
        recipients = self.audience(self.current_channel, source_agent.name)
        addressee = target if target in recipients else None
        to = f" (to {addressee})" if addressee else ""
        for name in recipients:
            self.get_agent_by_name(name).socialize(
                f"In the {channel['name']}, {source_agent.name}{to} wrote: {content}", source=source_agent
            )
        self.deliveries.append(
            {
                "round": self.current_round,
                "channel": self.current_channel,
                "source": source_agent.name,
                "target": addressee,
                "recipients": recipients,
            }
        )

    def post_scripted(self, channel_id: str, source_name: str, when: str, text: str, tell_source: bool = False) -> None:
        """Deliver a real, scripted statement as a post by an agent (option B: governments' real words).

        With ``tell_source`` (HS6) the posting agent is also told what it posted, so a government that talks in the
        diplomatic channel knows its own public statements.
        """

        channel = self.channels[channel_id]
        recipients = self.audience(channel_id, source_name)
        source = self.get_agent_by_name(source_name)
        if tell_source:
            source.socialize(f"You posted in the {channel['name']} ({when}): {text}", source=self)
        for name in recipients:
            self.get_agent_by_name(name).socialize(
                f"In the {channel['name']}, {source_name} posted ({when}): {text}", source=source
            )
        self.deliveries.append(
            {"round": self.current_round, "channel": channel_id, "source": source_name, "target": None,
             "recipients": recipients, "scripted": True}
        )

    def _handle_reach_out(self, source_agent: TinyPerson, content: str, target: str):
        # Nobody can open a new line to someone outside their channels.
        return None

    def _handle_actions(self, source: TinyPerson, actions: list):
        super()._handle_actions(source, actions)
        for action in actions:
            if str(action.get("type", "")).upper() == "ACT" and action.get("content"):
                self._handle_act(source, str(action["content"]))

    def _handle_act(self, source_agent: TinyPerson, content: str) -> None:
        """HS7A: a free-form action. At most one a turn; shown in the channel where it was taken; a government's act
        also reaches everyone as news at the start of the next round."""

        if self.current_channel is None:
            raise RuntimeError("ACT outside a channel turn")
        accepted = self.acts_this_turn == 0
        self.acts_this_turn += 1
        record = {"round": self.current_round, "channel": self.current_channel, "source": source_agent.name,
                  "target": None, "act": True, "accepted": accepted}
        if accepted:
            channel = self.channels[self.current_channel]
            recipients = self.audience(self.current_channel, source_agent.name)
            for name in recipients:
                self.get_agent_by_name(name).socialize(
                    f"In the {channel['name']}, {source_agent.name} did: {content}", source=source_agent
                )
            record["recipients"] = recipients
            if source_agent.name in self.government_names:
                self.pending_public_acts.append({"source": source_agent.name, "content": content,
                                                 "round": self.current_round})
        self.deliveries.append(record)


# Preset fields added after pilot 1; left out of the hash while off, so HS1 keeps the hash pilot 1 recorded.
_LATER_SWITCHES = (
    "date_every_round", "governments_post_first", "governments_private_talk", "agent_actions", "min_output_per_round",
    "choose_channel", "trending_per_country", "quiet_round_next_day",
)

# HS7A: the ACT action, free-form. No list of action types and no examples (user, 2026-11-29: a list would skew what
# agents do). Same wording for citizens and governments.
ACT_DEFINITION = (
    "you can do something yourself, beyond writing a message. The content says in a sentence or two what you do. "
    "Only do what someone in your position could really do, and say what you do, not what comes of it. At most one "
    "ACT per turn."
)
ACT_CUE = " Here you can write, act, or both."
SILENCE_CUE = " You have not written anything or acted this round, and this is your last turn this round."

# HS8: the background facts (vote, news sources, social-media use) come with this note, so they read as a person's past
# rather than a view to perform (user, 2026-12-06: the facts must not skew what agents say).
BACKGROUND_NOTE = (
    "These facts describe your life before August 2026. They do not say what you think about anything that happens "
    "now."
)

# HS8: each agent's one turn a round, where it chooses where to write. TALK writes in its national feed.
REGIONAL_CHANNEL = "regional_thread"
TALK_REGIONAL_DEFINITION = (
    "you can write a message in the regional thread, which everyone in Singapore, Malaysia, Indonesia and Brunei "
    "can read. The content is your message. Use it instead of TALK when you want to write there."
)
NAME_TITLES = {"Haji", "Hajah", "Dr", "Madam", "Pengiran", "anak", "bin", "binti", "Mohd", "Muhammad"}


def society_order(preset: SocietyPreset, round_number: int) -> list[str]:
    """HS8: every citizen once a round, countries interleaved (one from each national feed in turn), rotating by
    round."""

    feeds = [c.speakers for c in preset.channels if c.channel_id != REGIONAL_CHANNEL]
    base = [aid for group in zip_longest(*feeds) for aid in group if aid is not None]
    shift = (round_number - 1) % len(base)
    return base[shift:] + base[:shift]


def home_channel(preset: SocietyPreset, agent_id: str) -> str:
    """The national feed an agent belongs to (HS8)."""

    homes = [c.channel_id for c in preset.channels if c.channel_id != REGIONAL_CHANNEL and agent_id in c.speakers]
    if len(homes) != 1:
        raise ValueError(f"{agent_id} must be in exactly one national feed, not {homes}")
    return homes[0]


def name_keys(name: str) -> list[str]:
    """What counts as naming someone in a reply: the full name, or any part of it of four letters or more that is not
    a title (Kelvin Tan: "Kelvin"; Lim Chee Keong: "Chee", "Keong"; Haji Kamaluddin: "Kamaluddin")."""

    parts = [w for w in name.split() if len(w) >= 4 and w not in NAME_TITLES]
    return [name] + parts


def trending(events: list[dict], round_number: int, channel_id: str, k: int) -> list[dict]:
    """The k most-replied delivered posts in a feed in one round, in posting order. A reply is a later post in the same
    feed, by someone else, addressed to the author (target) or naming them (name_keys); ties go to the earlier post.
    Mechanical, no selection by hand (plan section 3.2)."""

    posts = [
        e for e in events
        if e["round"] == round_number and e["type"] == "TALK" and e["channel"] == channel_id
        and e.get("accepted", True) and e["content"].strip()
    ]

    def replies(i: int) -> int:
        author = posts[i]["agent"]
        keys = name_keys(author)
        def names_author(later: dict) -> bool:
            return later.get("target") == author or any(
                re.search(rf"\b{re.escape(key)}\b", later["content"]) for key in keys
            )

        return sum(1 for later in posts[i + 1:] if later["agent"] != author and names_author(later))

    counts = [replies(i) for i in range(len(posts))]
    ranked = sorted(range(len(posts)), key=lambda i: (-counts[i], i))[:k]
    return [{**posts[i], "replies": counts[i]} for i in sorted(ranked)]


def _choice_cue(world: "ChannelWorld", home: str, speaker: str, acts: bool) -> str:
    feed = world.channels[home]
    readers = world.visible_audience(home, speaker)
    act = " You can also ACT." if acts else ""
    return (
        f"It is your turn. You can write in the {feed['name']} with TALK (read only by {', '.join(readers)}), or in "
        f"the regional thread with TALK_REGIONAL (read by everyone in Singapore, Malaysia, Indonesia and Brunei), or "
        f"write nothing. Write in one place per turn.{act}"
    )


def preset_sha256(preset: SocietyPreset) -> str:
    value = asdict(preset)
    for key in _LATER_SWITCHES:
        if not value[key]:
            del value[key]
    for agent in value["agents"].values():
        if not agent.get("background"):
            agent.pop("background", None)
    for channel in value["channels"]:
        for key in ("hidden_readers", "cue_note"):
            if not channel[key]:
                del channel[key]
    for stage in value["stages"]:
        if not stage.get("posts"):
            stage.pop("posts", None)
    encoded = json.dumps(value, ensure_ascii=False, sort_keys=True).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def _persona(preset: SocietyPreset, agent) -> dict[str, Any]:
    style = preset.government_style if agent.kind == "government" else preset.style
    base = AgentPreset(
        age=agent.age or 18,
        role=agent.role,
        immediate_priority=agent.immediate_priority,
        private_knowledge=agent.private_knowledge,
        initial_observation=agent.initial_observation,
        interaction_style=style,
        behavioral_guidance=_GUIDANCE,
    )
    fields = {**asdict(base), "country_of_residence": agent.country}
    if agent.biography:
        fields["biography"] = agent.biography
    persona = _agent_persona(
        agent.agent_id,
        fields,
        timing_free=True,
        conversation_only=True,
        priced_priority=True,
        pinned_setting=preset.setting,
    )
    if agent.age is None:
        persona.pop("age")
    if agent.background:
        persona["background_facts"] = [BACKGROUND_NOTE, *agent.background]
    return persona


def channel_order(preset: SocietyPreset, round_number: int, after_cutoff: bool) -> list[tuple[str, list[str]]]:
    """Channels in fixed order; each channel's speakers rotate by round; governments only after the cutoff."""

    order = []
    for channel in preset.channels:
        private_ok = preset.governments_private_talk and channel.channel_id == "diplomatic"
        speakers = [
            s for s in channel.speakers
            if after_cutoff or private_ok or preset.agents[s].kind != "government"
        ]
        if not speakers:
            continue
        if preset.governments_post_first:
            groups = [
                [s for s in speakers if preset.agents[s].kind == "government"],
                [s for s in speakers if preset.agents[s].kind != "government"],
            ]
        else:
            groups = [speakers]
        ordered = []
        for group in groups:
            if group:
                shift = (round_number - 1) % len(group)
                ordered += group[shift:] + group[:shift]
        order.append((channel.channel_id, ordered))
    return order


def round_date(preset: SocietyPreset, round_number: int) -> str:
    """Date of a round: the stage's date for its first round, then evenly spread towards the next stage's date."""

    from datetime import date, timedelta

    rps = preset.rounds_per_stage
    index, offset = divmod(round_number - 1, rps)
    if index >= len(preset.stages):
        index, offset = len(preset.stages) - 1, offset + (index - len(preset.stages) + 1) * rps
    start = date.fromisoformat(preset.stages[index].date)
    if preset.quiet_round_next_day:
        # HS8: news round, then a quiet round dated the next day (news_injection.md section 1).
        return (start + timedelta(days=offset)).strftime("%A %d %B %Y").replace(" 0", " ")
    if index + 1 < len(preset.stages):
        gap = (date.fromisoformat(preset.stages[index + 1].date) - start).days
    else:
        gap = 3 * rps
    day = start + timedelta(days=gap * offset // rps)
    return day.strftime("%A %d %B %Y").replace(" 0", " ")


def build_world(preset: SocietyPreset) -> tuple[ChannelWorld, dict[str, TinyPerson]]:
    reset_simulation_state()
    people: dict[str, TinyPerson] = {}
    for agent_id, agent in preset.agents.items():
        person = TinyPerson(name=agent.name)
        person._prompt_template_path = str(SOCIETY_PROMPT_PATH)
        person.include_persona_definitions(_persona(preset, agent))
        person.episodic_memory.lookback_length = preset.memory_lookback
        if preset.agent_actions or preset.choose_channel:
            # Added through TinyTroupe's faculty hook ({{{actions_definitions_prompt}}}), so the shared template file
            # and every earlier preset's prompt stay byte-for-byte the same.
            from tinytroupe.agent.mental_faculty import CustomMentalFaculty

            configs = {}
            if preset.choose_channel:
                configs["TALK_REGIONAL"] = {"description": TALK_REGIONAL_DEFINITION, "function": None}
            if preset.agent_actions:
                configs["ACT"] = {"description": ACT_DEFINITION, "function": None}
            if preset.choose_channel:
                # TinyTroupe strips the faculty text and then indents every line by two spaces, so a second action
                # line written as "  - X" ends up nested ("    - X"). HS8's faculty writes "- X" lines, which come out
                # level with the template's own actions. HS7A (one action) keeps its prompt byte for byte.
                class _LevelFaculty(CustomMentalFaculty):
                    def actions_definitions_prompt(self) -> str:
                        return "".join(f"- {n.upper()}: {c['description']}\n" for n, c in self.actions_configs.items())

                person.add_mental_faculty(_LevelFaculty("acting", actions_configs=configs))
            else:
                person.add_mental_faculty(CustomMentalFaculty("acting", actions_configs=configs))
        people[agent_id] = person
    channels = {
        c.channel_id: {
            "name": c.name,
            "description": c.description,
            "speakers": [preset.agents[s].name for s in c.speakers],
            "readers": [preset.agents[s].name for s in c.readers],
            "hidden_readers": [preset.agents[s].name for s in c.hidden_readers],
            "cue_note": c.cue_note,
        }
        for c in preset.channels
    }
    world = ChannelWorld(
        name=f"{preset.preset_id} — {preset.title}",
        agents=list(people.values()),
        initial_datetime=datetime.fromisoformat(preset.stages[0].date + START_TIME),
        broadcast_if_no_target=False,
        channels=channels,
    )
    # Kept on the world so checkpoints (encode_complete_state copies __dict__) carry them.
    world.government_names = [a.name for a in preset.agents.values() if a.kind == "government"]
    world.pending_public_acts = []
    world.acts_this_turn = 0
    who = "people and governments" if world.government_names else "people"
    context = [
        f"You are taking part in a simulated online society of {who} in Singapore, Malaysia, Indonesia and Brunei.",
        preset.setting,
        "Act only on information you have been given or have encountered. Do not invent major external events or "
        "force a conflict, agreement, or resolution.",
    ]
    for agent_id, person in people.items():
        agent = preset.agents[agent_id]
        person.move_to("Online", context=context)
        person._update_cognitive_state(goals=agent.immediate_priority, attention=agent.initial_observation)
        person.socialize(
            f"Your initial observation: {agent.initial_observation}\n"
            f"Your private knowledge: {agent.private_knowledge}\n"
            "Other people do not automatically know this private information.",
            source=world,
        )
    # Each agent knows the people it shares a channel with (as speaker or reader). A hidden reader knows the
    # channel's members; the members are not told about it.
    for agent_id, person in people.items():
        name = preset.agents[agent_id].name
        for other_id, other in people.items():
            if other is person:
                continue
            shared = [
                c["name"]
                for c in channels.values()
                if name in c["speakers"] + c["readers"] + c["hidden_readers"]
                and other.name in c["speakers"] + c["readers"]
            ]
            if shared:
                person.make_agent_accessible(
                    other,
                    f"From {preset.agents[other_id].country}; you are both in: {', '.join(shared)}. Do not assume "
                    "unstated traits or private information about them.",
                )
    return world, people


def _turn_cue(world: ChannelWorld, channel_id: str, speaker: str, extra: str = "") -> str:
    channel = world.channels[channel_id]
    others = world.visible_audience(channel_id, speaker)
    note = f" {channel['cue_note']}" if channel.get("cue_note") else ""
    return (
        f"You are now in the {channel['name']}, {channel['description']}. Who can read what you write here: "
        f"{', '.join(others)}. Anything you write now is seen only there.{note}{extra}"
    )


def last_turns(order: list[tuple[str, list[str]]]) -> dict[str, str]:
    """Each agent's last channel in a round (where the per-round minimum is checked)."""

    last = {}
    for channel_id, speakers in order:
        for agent_id in speakers:
            last[agent_id] = channel_id
    return last


def produced_output(popped: list[dict], act_accepted: bool) -> bool:
    """A turn counts as output if it has a non-empty TALK or an accepted ACT."""

    talked = any(str(a.get("type", "")).upper() == "TALK" and str(a.get("content") or "").strip() for a in popped)
    return talked or act_accepted


def _call_records() -> list[dict]:
    from tinytroupe.clients import client

    llm_client = client()
    return llm_client.get_call_records() if hasattr(llm_client, "get_call_records") else []


def _reset_usage() -> None:
    from tinytroupe.clients import client

    llm_client = client()
    if hasattr(llm_client, "reset_usage_tracking"):
        llm_client.reset_usage_tracking()


def _restore_call_records(records: list[dict]) -> None:
    from tinytroupe.clients import client

    llm_client = client()
    if records and hasattr(llm_client, "restore_call_records"):
        llm_client.restore_call_records(records)


def run_society(
    *,
    preset: SocietyPreset,
    run_id: str,
    output_dir: Path,
    cutoff_stage: int,
    free_rounds: int,
    simulation_model: str,
    fork_from: Path | None = None,
) -> dict[str, Any]:
    """Run (or resume, or fork from a cutoff checkpoint) one society run and save its transcript."""

    transcript_path = output_dir / "transcripts" / f"{run_id}.json"
    if transcript_path.exists():
        return read_json(transcript_path)
    rps = preset.rounds_per_stage
    cutoff_round = cutoff_stage * rps
    total_rounds = cutoff_round + free_rounds
    sha = preset_sha256(preset)
    expected = {
        "version": CHECKPOINT_VERSION,
        "preset_id": preset.preset_id,
        "preset_sha256": sha,
        "agent_prompt_sha256": file_sha256(SOCIETY_PROMPT_PATH),
        "simulation_model": simulation_model,
        "cutoff_stage": cutoff_stage,
    }

    world, people = build_world(preset)
    _reset_usage()
    checkpoint_path = output_dir / "checkpoints" / f"{run_id}.json"
    events: list[dict] = []
    actions: list[dict] = []
    round_records: list[dict] = []
    history: dict[str, Any] | None = None
    completed = 0
    started_at = utc_now()

    resuming = checkpoint_path.exists()
    if resuming:
        saved = read_json(checkpoint_path)
    elif fork_from is not None:
        saved = read_json(fork_from)
        if saved.get("completed_round") != cutoff_round:
            raise ValueError(f"{fork_from} is not a cutoff checkpoint for stage {cutoff_stage}")
        history = {
            "forked_from_run": saved["run_id"],
            "checkpoint": str(fork_from),
            "history_resources": aggregate_resources(saved.get("api_calls", [])),
        }
    else:
        saved = None
    if saved is not None:
        mismatches = {k: (saved.get(k), v) for k, v in expected.items() if saved.get(k) != v}
        if mismatches:
            raise ValueError(f"Checkpoint does not match this run: {mismatches}")
        world.decode_complete_state(saved["world_state"])
        if resuming:
            # A fork's own cost starts at zero; only a resumed run carries its earlier calls.
            _restore_call_records(saved.get("api_calls", []))
            history = saved.get("history")
            started_at = saved.get("started_at", started_at)
        events, actions, round_records = saved["events"], saved["actions"], saved["round_records"]
        completed = saved["completed_round"]

    turn = max([e["turn"] for e in events], default=0)
    wall_start = time.perf_counter()
    for round_number in range(completed + 1, total_rounds + 1):
        print(f"[{run_id}] round {round_number}/{total_rounds}", flush=True)
        call_start = len(_call_records())
        round_start = time.perf_counter()
        world.current_round = round_number
        after_cutoff = round_number > cutoff_round
        news = None
        posted: list[str] = []
        if (round_number - 1) % rps == 0:
            stage_number = (round_number - 1) // rps + 1
            if stage_number <= len(preset.stages):
                stage = preset.stages[stage_number - 1]
                news = stage.news if stage_number <= cutoff_stage else stage.physical
                for person in people.values():
                    person.socialize(f"News update: {news}", source=world)
                    # Kept in the persona too, so earlier news stays in every prompt after the memory window moves on.
                    person.include_persona_definitions({"news_so_far": {stage.date: news}})
                events.append(
                    {"round": round_number, "turn": 0, "agent": "Environment", "action_index": 0, "type": "OBSERVE",
                     "content": news, "target": None, "channel": "news"}
                )
                # Option B (HS5): the governments' real statements, posted by the government agents in the public
                # feed after the news. Scripted, not generated; only for stages within the real history.
                if stage_number <= cutoff_stage:
                    for agent_id, when, text in stage.posts:
                        name = preset.agents[agent_id].name
                        world.post_scripted("public_feed", name, when, text, tell_source=preset.governments_private_talk)
                        posted.append(f"{name} ({when}): {text}")
                        for person in people.values():
                            person.include_persona_definitions(
                                {"government_statements_so_far": {f"{stage.date} {name} ({when})": text}}
                            )
                        events.append(
                            {"round": round_number, "turn": 0, "agent": name, "action_index": 0, "type": "POST",
                             "content": f"({when}) {text}", "target": None, "channel": "public_feed"}
                        )
        if news is None and preset.date_every_round:
            dated = f"It is now {round_date(preset, round_number)}."
            for person in people.values():
                person.socialize(dated, source=world)
            events.append(
                {"round": round_number, "turn": 0, "agent": "Environment", "action_index": 0, "type": "OBSERVE",
                 "content": dated, "target": None, "channel": "date"}
            )
        # HS7A: governments' acts from the previous round reach everyone as news, and stay in every persona.
        government_acts: list[str] = []
        for act in getattr(world, "pending_public_acts", []):
            text = f"{act['source']}: {act['content']}"
            # One key per act: the first act of a round keeps "round N" (as in the HS7A pilot); a second act in
            # the same round gets "round N (2)" instead of clashing with the first (crash in hs7a-e2e3, round 10).
            known = next(iter(people.values()))._persona.get("government_actions_so_far", {})
            key, extra = f"round {act['round']}", 2
            while key in known and known[key] != text:
                key, extra = f"round {act['round']} ({extra})", extra + 1
            for person in people.values():
                person.socialize(f"News of a government action: {text}", source=world)
                person.include_persona_definitions({"government_actions_so_far": {key: text}})
            government_acts.append(text)
            events.append(
                {"round": round_number, "turn": 0, "agent": act["source"], "action_index": 0, "type": "OBSERVE",
                 "content": text, "target": None, "channel": "government_action"}
            )
        world.pending_public_acts = []
        # HS8: the most-replied posts of the previous round in each other country's feed.
        digest: dict[str, list[dict]] = {}
        if preset.trending_per_country and round_number > 1:
            feeds = [c.channel_id for c in preset.channels if c.channel_id != REGIONAL_CHANNEL]
            top = {cid: trending(events, round_number - 1, cid, preset.trending_per_country) for cid in feeds}
            previous_day = round_date(preset, round_number - 1)
            for agent_id, person in people.items():
                home = home_channel(preset, agent_id)
                lines = [
                    f"- In the {world.channels[cid]['name']}, {e['agent']} wrote: {e['content']}"
                    for cid, posts in top.items() if cid != home for e in posts
                ]
                if lines:
                    person.socialize(
                        f"Trending in other countries' feeds (their most-replied posts on {previous_day}):\n"
                        + "\n".join(lines),
                        source=world,
                    )
            for cid, posts in top.items():
                digest[cid] = [{"agent": e["agent"], "turn": e["turn"], "replies": e["replies"]} for e in posts]
                for e in posts:
                    events.append(
                        {"round": round_number, "turn": 0, "agent": e["agent"], "action_index": 0, "type": "TRENDING",
                         "content": e["content"], "target": None, "channel": cid, "from_turn": e["turn"],
                         "replies": e["replies"]}
                    )
        order = channel_order(preset, round_number, after_cutoff)
        final_channel = last_turns(order)
        has_output: set[str] = set()
        had_turn: set[str] = set()
        reminded, retried, silent = [], [], []

        def take_turn(agent_id: str, channel_id: str, extra: str, retry: bool) -> bool:
            nonlocal turn
            person = people[agent_id]
            world.current_channel = channel_id
            world.acts_this_turn = 0
            person.socialize(_turn_cue(world, channel_id, person.name, extra), source=world)
            generated = person.act(return_actions=True)
            popped = person.pop_latest_actions()
            world._handle_actions(person, popped)
            act_accepted = world.acts_this_turn > 0
            world.current_channel = None
            turn += 1
            actions.append({"round": round_number, "channel": channel_id, "agent": person.name, "generated": generated,
                            **({"retry": True} if retry else {})})
            acts_seen = 0
            for index, action in enumerate(popped, start=1):
                kind = str(action.get("type", "UNKNOWN")).upper()
                event = {"round": round_number, "turn": turn, "agent": person.name, "action_index": index, "type": kind,
                         "content": str(action.get("content") or ""), "target": action.get("target"),
                         "channel": channel_id}
                if kind == "ACT":
                    acts_seen += 1
                    event["accepted"] = acts_seen == 1 and bool(event["content"])
                if retry:
                    event["retry"] = True
                events.append(event)
            return produced_output(popped, act_accepted)

        def take_choice_turn(agent_id: str) -> None:
            """HS8: one turn; the first message's place (national feed or regional thread) is where this turn's
            messages and act go; a message for the other place is recorded but not delivered."""

            nonlocal turn
            person = people[agent_id]
            home = home_channel(preset, agent_id)
            person.socialize(_choice_cue(world, home, person.name, preset.agent_actions), source=world)
            generated = person.act(return_actions=True)
            popped = person.pop_latest_actions()

            def kind_of(action: dict) -> str:
                return str(action.get("type", "UNKNOWN")).upper()

            def place_of(kind: str) -> str:
                return REGIONAL_CHANNEL if kind == "TALK_REGIONAL" else home

            messages = [a for a in popped if kind_of(a) in ("TALK", "TALK_REGIONAL") and str(a.get("content") or "").strip()]
            place = place_of(kind_of(messages[0])) if messages else home
            deliver = []
            for action in popped:
                kind = kind_of(action)
                if kind in ("TALK", "TALK_REGIONAL"):
                    if place_of(kind) != place:
                        continue
                    action = {**action, "type": "TALK"}
                deliver.append(action)
            world.current_channel = place
            world.acts_this_turn = 0
            world._handle_actions(person, deliver)
            world.current_channel = None
            turn += 1
            actions.append({"round": round_number, "channel": place, "agent": person.name, "generated": generated})
            acts_seen = 0
            for index, action in enumerate(popped, start=1):
                kind = kind_of(action)
                event = {"round": round_number, "turn": turn, "agent": person.name, "action_index": index,
                         "type": "TALK" if kind == "TALK_REGIONAL" else kind,
                         "content": str(action.get("content") or ""), "target": action.get("target"), "channel": place}
                if kind in ("TALK", "TALK_REGIONAL"):
                    event["channel"] = place_of(kind)
                    if kind == "TALK_REGIONAL":
                        event["via"] = "TALK_REGIONAL"
                    if place_of(kind) != place:
                        event["accepted"] = False
                if kind == "ACT":
                    acts_seen += 1
                    event["accepted"] = acts_seen == 1 and bool(event["content"])
                events.append(event)

        if preset.choose_channel:
            order = []
            for agent_id in society_order(preset, round_number):
                take_choice_turn(agent_id)
        for channel_id, speakers in order:
            for agent_id in speakers:
                extra = ACT_CUE if preset.agent_actions else ""
                check = preset.min_output_per_round and final_channel[agent_id] == channel_id
                # Reminder only after an earlier silent turn this round (governments have a single turn a round).
                if check and agent_id in had_turn and agent_id not in has_output:
                    reminded.append(agent_id)
                    first_extra = extra + SILENCE_CUE
                else:
                    first_extra = extra
                had_turn.add(agent_id)
                if take_turn(agent_id, channel_id, first_extra, retry=False):
                    has_output.add(agent_id)
                elif check and agent_id not in has_output:
                    retried.append(agent_id)
                    if take_turn(agent_id, channel_id, extra + SILENCE_CUE, retry=True):
                        has_output.add(agent_id)
                    else:
                        silent.append(agent_id)
        round_records.append(
            {"round": round_number, "after_cutoff": after_cutoff, "news": news, "posts": posted,
             "wall_time_ms": round((time.perf_counter() - round_start) * 1000, 3),
             "call_start": call_start, "call_end": len(_call_records()),
             **({"government_acts": government_acts} if preset.agent_actions else {}),
             **({"trending": digest} if preset.trending_per_country else {}),
             **({"reminded": reminded, "retried": retried, "silent_after_retry": silent}
                if preset.min_output_per_round else {})}
        )
        state = {
            **expected,
            "run_id": run_id,
            "started_at": started_at,
            "checkpointed_at": utc_now(),
            "completed_round": round_number,
            "history": history,
            "events": events,
            "actions": actions,
            "round_records": round_records,
            "api_calls": _call_records(),
            "world_state": world.encode_complete_state(),
        }
        write_json_replace(checkpoint_path, state)
        if round_number == cutoff_round:
            # Kept after the run, so free-play forecasts can be forked from the end of the real history.
            write_json_replace(output_dir / "checkpoints" / f"{run_id}-cutoff.json", state)

    call_records = _call_records()
    # The coder's "news update" for a stage includes the scripted government posts, so it knows what agents reacted to.
    delivered = {
        r["round"]: r["news"] + ("\nGovernment posts in the public feed: " + " | ".join(r["posts"]) if r.get("posts") else "")
        for r in round_records
        if r.get("news")
    }
    transcript = {
        "schema_version": TRANSCRIPT_SCHEMA_VERSION,
        "kind": "society",
        "run": {
            "run_id": run_id,
            "preset_id": preset.preset_id,
            "cutoff_stage": cutoff_stage,
            "cutoff_round": cutoff_round,
            "free_rounds": free_rounds,
            "rounds": total_rounds,
            "simulation_model": simulation_model,
            "started_at": started_at,
            "finished_at": utc_now(),
            "wall_time_ms": round((time.perf_counter() - wall_start) * 1000, 3),
            "simulation_resources": aggregate_resources(call_records),
            "history": history,
        },
        "provenance": {
            "git_commit": git_commit(),
            "preset_sha256": sha,
            "agent_prompt_sha256": file_sha256(SOCIETY_PROMPT_PATH),
        },
        "society": asdict(preset),
        # Same keys the four-agent transcripts use, so tools/haze_stage_coder.py reads both.
        "scenario": {
            "agents": {
                aid: {"display_name": a.name, "country": a.country, "kind": a.kind}
                for aid, a in preset.agents.items()
            },
            "profile_treatment": {"countries": {aid: a.country for aid, a in preset.agents.items()}},
            "shared_setting": preset.setting,
            "shared_trigger": delivered.get(1, ""),
            "round_observations": {r: text for r, text in delivered.items() if r != 1},
        },
        "events": events,
        "private_and_public_actions": actions,
        "round_records": round_records,
        "deliveries": world.deliveries,
    }
    write_text_once(output_dir / "transcripts" / f"{run_id}.md", transcript_markdown(transcript, world))
    write_json_replace(
        output_dir / "resources" / f"{run_id}.json",
        {"run_id": run_id, "simulation_api_calls": call_records, "simulation_resources": aggregate_resources(call_records)},
    )
    write_json_once(transcript_path, transcript)
    checkpoint_path.unlink(missing_ok=True)
    return transcript


def transcript_markdown(transcript: dict, world: ChannelWorld) -> str:
    run = transcript["run"]
    lines = [
        f"# {run['run_id']} — society transcript",
        "",
        f"Cutoff after stage {run['cutoff_stage']} (round {run['cutoff_round']}); {run['free_rounds']} free rounds.",
        "",
        "## Setting",
        "",
        transcript["society"]["setting"],
    ]
    by_round: dict[int, list[dict]] = {}
    for e in transcript["events"]:
        by_round.setdefault(e["round"], []).append(e)
    for round_number in sorted(by_round):
        free = " (free play)" if round_number > run["cutoff_round"] else ""
        lines += ["", f"## Round {round_number}{free}"]
        current = None
        for e in by_round[round_number]:
            if e["type"] == "OBSERVE":
                label = {"date": "Date", "government_action": "Government action (news)"}.get(e.get("channel"), "News")
                lines += ["", f"**{label}:** {e['content']}"]
                continue
            if e["type"] == "POST":
                lines += [f"- **{e['agent']}** (real statement, scripted): {e['content']}"]
                continue
            if e["type"] == "TRENDING":
                lines += [f"- *Trending from the {world.channels[e['channel']]['name']}:* {e['agent']} "
                          f"({e['replies']} replies)"]
                continue
            if e["type"] not in ("TALK", "ACT"):
                continue
            if e["channel"] != current:
                current = e["channel"]
                lines += ["", f"### {world.channels[current]['name']}", ""]
            if e["type"] == "ACT":
                dropped = "" if e.get("accepted", True) else " (not delivered: one act per turn)"
                lines.append(f"- **{e['agent']}** *did:* {e['content']}{dropped}")
                continue
            to = f" (to {e['target']})" if e.get("target") else ""
            dropped = " (not delivered: one place per turn)" if e.get("accepted") is False else ""
            lines.append(f"- **{e['agent']}**{to}: {e['content']}{dropped}")
    return "\n".join(lines) + "\n"
