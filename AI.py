from cerebras.cloud.sdk import Cerebras
import os
client = Cerebras(
    api_key=os.environ.get("Api_key"))
Styles = {"1" : "Перепиши текст без ошибок. Ничего не добавляй от себя. Просто перепиши текст по правилам орфографии"}

def main():
    text = input("Typing_Text")
    promt = Styles["1"]

    completion = client.chat.completions.create (
        model="llama3.1-8b", 
        messages=[{"role":"system","content":promt}, {"role":"user","content":text}],
        max_completion_tokens = 1042,
        temperature = 0.2,
        top_p = 1, 
        stream = False,
    )
    answer = completion.choices[0].message.content
    print(answer)


if __name__ == "__main__":
    main()
    

