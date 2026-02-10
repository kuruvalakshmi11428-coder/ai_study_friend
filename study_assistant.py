import string
import nltk

def preprocess(text):
    text = text.lower()
    for char in string.punctuation:
        text=text.replace(char, "")
        return text
def main():
    study_text=("AI is a powerful tool that can helpful for Education and healthcare. ")

    sentences = [s.strip() for s in study_text.split(".") if s.strip()]
    while True:
        user_question = input("\n Ask your question:")
        if user_question.lower() == "exit":
            print("Thanks for using the study assistant!")
            break
        else:
            preprocessed_question = preprocess(user_question)
            print("Processed question:", preprocessed_question)
if __name__ == "__main__":
            main()