
def bot(msg):
    answer = "bot: Hello, I am a chatbot. How can I help you?"
    return answer


def main():
    user_input = input("Ask something: ")
    bot_answer = bot(user_input)
    print(bot_answer)


if __name__ == "__main__":
    main()
