from enum import Enum, auto


class TaskPriority(Enum):
    # Values increase with urgency, so sorting by value puts HIGH last
    # when ascending and first when reverse=True.
    LOW = auto()
    MEDIUM = auto()
    HIGH = auto()
