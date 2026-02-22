from patterns import patterns
from logger import log_message

class ChatBot:
    def __init__(self, patterns):
        self.name = None           
        self.patterns = patterns  

    def process(self, message: str) -> str:
        for pattern, handler in self.patterns:
            match = pattern.search(message)
            if match:
                return handler(self, match)
        return "Я не понимаю запрос."

def main():
    bot = ChatBot(patterns)

    while True:
        user_input = input("Вы: ").strip()
        if not user_input:
            continue

        response = bot.process(user_input)
        print("Бот:", response)
        
        log_message(user_input, response)

        if response == "До свидания!":
            break

if __name__ == "__main__":
    main()