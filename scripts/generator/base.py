from abc import ABC, abstractmethod

from scripts.generator.helpers import DirtyDataHelper
from scripts.generator import config

class BaseFactory(ABC):
    """Base factory sharing config and dirty data helper across all factories."""

    def __init__(self, config: config.GeneratorConfig) -> None:
        self.config = config
        self.dirty = DirtyDataHelper()

    @abstractmethod
    def create_record(self, record_id: int) -> dict:
        pass