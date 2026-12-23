from enum import StrEnum


class MessageStatus(StrEnum):
    RECEIVED = "RECEIVED"
    RETRY = "RETRY"
    CLASSIFIED = "CLASSIFIED"
    MANUAL_REVIEW = "MANUAL_REVIEW"
