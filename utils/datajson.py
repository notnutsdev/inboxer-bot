"""
Data.json manipulation utility.
Why use a json file instead of a database?
I could've used sqlite, but I'm lazy and this bot is only meant to be used on one server. Might migrate to sqlite in the future.
"""
import json
from typing import Any

path = "./data.json"

class DataJSON:
    @staticmethod
    def to_dict() -> dict:
        """Returns the config.json file as a dict."""
        with open(path, "r") as f:
            return json.load(f)

    def get(key: str) -> str|list|dict|None:
        """Gets a key from the data.json file and returns it's value."""
        return DataJSON.to_dict().get(key)
    
    def set(key: str, value: Any) -> None:
        """Sets a key to the given value."""
        data = DataJSON.to_dict()
        data[key] = value
        with open(path, 'w') as f:
            json.dump(data, f, indent=4)

    def append(key: str, value: Any) -> None:
        """Appends an element to an array."""
        data = DataJSON.to_dict()

        if not data.get(key):
            raise KeyError()
        if type(data[key]) != list:
            raise TypeError("The data associated to this key isn't a list/array")
        
        data[key].append(value)
        with open(path, 'w') as f:
            json.dump(data, f, indent=4)
    
    # For dict conversions
    def __iter__(self):
        for key, value in DataJSON.to_dict().items():
            yield key, value

    # For string conversions
    def __str__(self):
        return str(DataJSON.to_dict())