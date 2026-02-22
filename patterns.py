import re
from handlers import (
    handle_greeting,
    handle_farewell,
    handle_set_name,
    handle_weather,
    handle_addition,      
    handle_how_are_you,   
    handle_time           
)

patterns = [
    (re.compile(r"^(здравствуй|здравствуйте|привет|добрый день)$", re.IGNORECASE), handle_greeting),
    (re.compile(r"^(пока|до свидания)$", re.IGNORECASE), handle_farewell),
    (re.compile(r"меня зовут ([а-яА-Яё]+)", re.IGNORECASE), handle_set_name),
    (re.compile(r"погода в ([а-яА-Яё\s-]+)", re.IGNORECASE), handle_weather),
    (re.compile(r"как (у тебя )?дела", re.IGNORECASE), handle_how_are_you),       
    (re.compile(r"(какое)\s+время", re.IGNORECASE), handle_time),
    (re.compile(r"(\d+)\s*\+\s*(\d+)", re.IGNORECASE), handle_addition),             
]