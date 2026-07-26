from __future__ import annotations

from enum import Enum
from typing import Optional, List
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator


class TaskStatus(str, Enum):
    TODO = "ToDo"
    IN_PROGRESS = "InProgress"
    DONE = "Done"


class TaskPriority(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"


class TaskCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str
    description: Optional[str] = ""
    status: TaskStatus = TaskStatus.TODO
    priority: TaskPriority = TaskPriority.MEDIUM
    assignee: Optional[str] = None
    due_date: Optional[datetime] = None
    tags: List[str] = Field(default_factory=list)

    @field_validator("title", mode="before")
    def _strip_title_before(cls, v: str) -> str:
        if isinstance(v, str):
            return v.strip()
        return v

    @field_validator("title")
    def _validate_title(cls, v: str) -> str:
        if not v:
            raise ValueError("title must not be blank")
        if len(v) > 200:
            raise ValueError("title must be at most 200 characters")
        return v

    @field_validator("tags", mode="before")
    def _normalize_tags(cls, tags: Optional[List[str]]) -> List[str]:
        normalized_tags: List[str] = []
        for tag in tags:
            if not isinstance(tag, str):
                raise TypeError("tags must be a list of strings")
            trimmed = tag.strip()
            if not trimmed:
                raise ValueError("tags must not be empty after trimming")
            normalized_tags.append(trimmed)
        return normalized_tags


class TaskUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[TaskStatus] = None
    priority: Optional[TaskPriority] = None
    assignee: Optional[str] = None
    due_date: Optional[datetime] = None
    tags: Optional[List[str]] = None

    @field_validator("title", mode="before")
    def _strip_title_before(cls, v: Optional[str]) -> Optional[str]:
        if isinstance(v, str):
            return v.strip()
        return v

    @field_validator("title")
    def _validate_title(cls, v: Optional[str]) -> Optional[str]:
        if v is None:
            return v
        if not v:
            raise ValueError("title must not be blank")
        if len(v) > 200:
            raise ValueError("title must be at most 200 characters")
        return v

    @field_validator("tags", mode="before")
    def _normalize_tags(cls, tags: Optional[List[str]]) -> Optional[List[str]]:
        if tags is None:
            return None
        normalized_tags: List[str] = []
        for tag in tags:
            if not isinstance(tag, str):
                raise TypeError("tags must be a list of strings")
            trimmed = tag.strip()
            if not trimmed:
                raise ValueError("tags must not be empty after trimming")
            normalized_tags.append(trimmed)
        return normalized_tags


class TaskResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str
    title: str
    description: str
    status: TaskStatus
    priority: TaskPriority
    assignee: Optional[str]
    due_date: Optional[datetime] = None
    tags: List[str] = Field(default_factory=list)
    created_at: datetime
    updated_at: datetime
