"""Writes one line for each time the car touches something, instead of one for every simulator step.

Gazebo sends a contact message 1000 times per second while two things touch, which made huge files. Messages from
the same pair that are very close in time are joined into one "episode", with its start, end and number of
messages. Each episode is written when it starts, so nothing is lost if the recorder is closed.
"""
import json
from pathlib import Path

EPISODE_GAP = 0.05   # s sim without a message that ends an episode
CHECKPOINT = 1.0     # s sim between rewrites of a long episode


def _key(contact):
    return (contact.get('source'), contact.get('other'), contact.get('pillar'), contact.get('robot'))


def _max(a, b):
    return b if a is None else a if b is None else max(a, b)


class EpisodeLog:
    """Group contact messages (dicts with ``sim_time``) into episodes."""

    def __init__(self, stream=None):
        self.stream = stream
        self.open = {}
        self.episodes = []
        self._written = {}

    def add(self, contact):
        key, t = _key(contact), contact['sim_time']
        episode = self.open.get(key)
        if episode is not None and t - episode['end_sim_time'] <= EPISODE_GAP:
            episode.update(end_sim_time=t, messages=episode['messages']+1,
                           max_depth=_max(episode.get('max_depth'), contact.get('max_depth')),
                           points=_max(episode.get('points'), contact.get('points')))
            if t - self._written[episode['episode']] >= CHECKPOINT:
                self._write(episode)
            return
        if episode is not None:
            self._write(episode)
        episode = dict(contact, episode=len(self.episodes), end_sim_time=t, messages=1)
        self.open[key] = episode
        self.episodes.append(episode)
        self._write(episode)

    def close(self):
        for episode in self.open.values():
            if self._written.get(episode['episode']) != episode['end_sim_time']:
                self._write(episode)
        self.open = {}

    def _write(self, episode):
        self._written[episode['episode']] = episode['end_sim_time']
        if self.stream is not None:
            self.stream.write(json.dumps(episode)+'\n')


def compact(contacts):
    """Episodes from per-message contact dicts (old log format), in start order."""
    log = EpisodeLog()
    for contact in contacts:
        log.add(contact)
    return log.episodes


def read(path):
    """Episodes from a contacts.jsonl in either format, sorted by start time."""
    records = [json.loads(line) for line in Path(path).read_text().splitlines() if line.strip()]
    legacy = [r for r in records if 'episode' not in r]
    latest = {}
    for r in records:
        if 'episode' in r:
            latest[r['episode']] = r
    episodes = list(latest.values()) + compact(legacy)
    return sorted(episodes, key=lambda e: e['sim_time'])


def message_count(episodes):
    """Contact messages behind a list of episodes (one per line in old logs)."""
    return sum(e.get('messages', 1) for e in episodes)
