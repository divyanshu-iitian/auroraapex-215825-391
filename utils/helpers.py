# utils/helpers.py

import json
from datetime import datetime
from typing import Any, Dict, List, Optional

def parse_json(data: str) -> Dict[str, Any]:
    """
    Parse a JSON string into a Python dictionary.
    
    Args:
        data (str): The JSON string to parse.
    
    Returns:
        Dict[str, Any]: The parsed Python dictionary.
        
    Raises:
        ValueError: If the input is not valid JSON.
    """
    try:
        return json.loads(data)
    except json.JSONDecodeError as e:
        raise ValueError(f"Failed to decode JSON: {e}") from e

def serialize_json(data_dict: Dict[str, Any]) -> str:
    """
    Serialize a Python dictionary into a JSON string.
    
    Args:
        data_dict (Dict[str, Any]): The Python dictionary to serialize.
    
    Returns:
        str: The serialized JSON string.
        
    Raises:
        ValueError: If the input is not serializable as JSON.
    """
    try:
        return json.dumps(data_dict)
    except TypeError as e:
        raise ValueError(f"Failed to serialize to JSON: {e}") from e

def get_current_timestamp() -> str:
    """
    Get the current timestamp in ISO format.
    
    Returns:
        str: The current timestamp in ISO format (YYYY-MM-DDTHH:MM:SS.ssssss).
    """
    return datetime.now().isoformat()

def parse_date(date_str: Optional[str], date_format: str = "%Y-%m-%d") -> Optional[datetime]:
    """
    Parse a date string into a datetime object.
    
    Args:
        date_str (Optional[str]): The date string to parse. If None, return None.
        date_format (str): The format of the date string.
    
    Returns:
        Optional[datetime]: The parsed datetime object or None if input is None.
        
    Raises:
        ValueError: If the input date string does not match the expected format.
    """
    if date_str is None:
        return None
    
    try:
        return datetime.strptime(date_str, date_format)
    except ValueError as e:
        raise ValueError(f"Invalid date format: {e}") from e

def format_date(date_obj: Optional[datetime], date_format: str = "%Y-%m-%d") -> Optional[str]:
    """
    Format a datetime object into a date string.
    
    Args:
        date_obj (Optional[datetime]): The datetime object to format. If None, return None.
        date_format (str): The desired format of the date string.
    
    Returns:
        Optional[str]: The formatted date string or None if input is None.
    """
    if date_obj is None:
        return None
    
    return date_obj.strftime(date_format)

def get_first_element(item_list: List[Any]) -> Any:
    """
    Get the first element of a list.

    Args:
        item_list (List[Any]): The list from which to retrieve the first element.
    
    Returns:
        Any: The first element of the list, or None if the list is empty.
    
    Raises:
        IndexError: If the input is an empty list.
    """
    try:
        return item_list[0]
    except IndexError as e:
        raise IndexError("List is empty") from e

def get_last_element(item_list: List[Any]) -> Any:
    """
    Get the last element of a list.

    Args:
        item_list (List[Any]): The list from which to retrieve the last element.
    
    Returns:
        Any: The last element of the list, or None if the list is empty.
    
    Raises:
        IndexError: If the input is an empty list.
    """
    try:
        return item_list[-1]
    except IndexError as e:
        raise IndexError("List is empty") from e

def filter_none_values(data_dict: Dict[str, Any]) -> Dict[str, Any]:
    """
    Remove all None values from a dictionary.

    Args:
        data_dict (Dict[str, Any]): The dictionary to filter.
    
    Returns:
        Dict[str, Any]: A new dictionary with None values removed.
    """
    return {k: v for k, v in data_dict.items() if v is not None}

def chunk_list(input_list: List[Any], chunk_size: int) -> List[List[Any]]:
    """
    Split a list into chunks of a specified size.

    Args:
        input_list (List[Any]): The list to chunk.
        chunk_size (int): The size of each chunk.
    
    Returns:
        List[List[Any]]: A list of chunks containing elements from the original list.
    """
    return [input_list[i:i + chunk_size] for i in range(0, len(input_list), chunk_size)]