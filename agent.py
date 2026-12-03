from dataclasses import dataclass, field
from typing import List, Dict


@dataclass
class Topic:
    name: str
    subject: str
    days_left: int
    mastery: int  # 0 to 100
    hours_needed: float
    missed: bool = False
    priority: float = 0.0


@dataclass
class StudyAgent:
    daily_hours: float = 3.0
    topics: List[Topic] = field(default_factory=list)
    logs: List[str] = field(default_factory=list)

    def add_topic(self, name: str, subject: str, days_left: int, mastery: int, hours_needed: float) -> None:
        self.topics.append(
            Topic(
                name=name,
                subject=subject,
                days_left=max(1, days_left),
                mastery=max(0, min(100, mastery)),
                hours_needed=max(0.5, hours_needed),
            )
        )
        self.logs.append(f"Added topic '{name}' ({subject}) with {mastery}% mastery and {days_left} days left.")

    def mark_missed(self, topic_name: str) -> None:
        for t in self.topics:
            if t.name == topic_name:
                t.missed = True
                self.logs.append(f"Observed missed session on '{t.name}' -> boosting priority.")
                break

    def record_low_quiz(self, topic_name: str, score: int) -> None:
        for t in self.topics:
            if t.name == topic_name:
                t.mastery = max(0, t.mastery - 20)
                t.missed = True
                self.logs.append(
                    f"Low quiz ({score}%) on '{t.name}' -> reduced mastery to {t.mastery}% and prioritized revision."
                )
                break

    def plan(self) -> Dict[str, List[Topic]]:
        # 1. Decide priority score for each topic
        for t in self.topics:
            weakness = 100 - t.mastery
            exam_urgency = 30 if t.days_left <= 5 else (15 if t.days_left <= 10 else 5)
            missed_boost = 25 if t.missed else 0
            t.priority = round(weakness + exam_urgency + missed_boost, 1)

        # 2. Sort highest priority first
        ranked = sorted(self.topics, key=lambda x: x.priority, reverse=True)

        # 3. Act: allocate blocks within daily_hours
        today_plan: List[Topic] = []
        backlog: List[Topic] = []
        used_hours = 0.0

        for t in ranked:
            if used_hours + t.hours_needed <= self.daily_hours:
                today_plan.append(t)
                used_hours += t.hours_needed
                t.missed = False
            else:
                backlog.append(t)

        self.logs.append(
            f"Planned {len(today_plan)} topic(s) ({used_hours:.1f}/{self.daily_hours:.1f} hrs); "
            f"{len(backlog)} topic(s) deferred."
        )
        return {"today": today_plan, "backlog": backlog}