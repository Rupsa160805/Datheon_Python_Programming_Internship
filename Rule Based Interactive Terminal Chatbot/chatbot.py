import json
import re
import random

#   CONFIGURATION

JSON_FILE = "sample_faq.json"

# LOAD JSON DATASET

def load_data(filename):

    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)

        # Validate the main JSON structure
        if not isinstance(data, dict):
            raise ValueError("JSON must contain an object.")

        if not isinstance(data.get("faqs"), list):
            raise ValueError("JSON must contain a 'faqs' list.")

        # Validate individual FAQ entries
        for index, faq in enumerate(data["faqs"]):

            if not isinstance(faq, dict):
                raise ValueError("Each FAQ must be an object.")

            if not all(key in faq for key in ("question", "keywords", "answer")):
                raise ValueError("An FAQ is missing a required field.")

            if not isinstance(faq["keywords"], list):
                raise ValueError("FAQ keywords must be a list.")

            if not isinstance(faq["question"], str) or not faq["question"].strip():
                raise ValueError("FAQ question must be a non-empty string.")

            if not isinstance(faq["answer"], str) or not faq["answer"].strip():
                raise ValueError("FAQ answer must be a non-empty string.")

            # The bundled dataset does not store intent values. Derive a
            # stable intent for each entry while preserving an existing one.
            if "intent" not in faq:
                faq["intent"] = f"faq_{index}"
            elif not isinstance(faq["intent"], str) or not faq["intent"].strip():
                raise ValueError("FAQ intent must be a non-empty string.")

        print("Dataset loaded successfully!")

        return data

    except FileNotFoundError:
        print(f"Error: File '{filename}' was not found.")
        return None

    except json.JSONDecodeError:
        print("Error: Your JSON file contains invalid syntax.")
        return None

    except ValueError as error:
        print("Dataset error:", error)
        return None

    except OSError as error:
        print("File error:", error)
        return None


#  NORMALIZE USER INPUT

def normalize_input(user_input):

    # Convert text to lowercase
    user_input = user_input.lower()

    # Remove extra spaces
    user_input = user_input.strip()

    # Replace punctuation with spaces
    user_input = re.sub(r"[^\w\s]", " ", user_input)

    # Remove repeated spaces
    user_input = re.sub(r"\s+", " ", user_input)

    return user_input

# GREETING AND EXIT RECOGNITION

def identify_command(user_input):

    if re.fullmatch(
        r"(hi|hello|hey|good morning|good afternoon|good evening)", user_input
    ):
        return "greeting"

    if re.fullmatch(r"(bye|goodbye|exit|quit)", user_input):
        return "exit"

    if user_input in ("help", "what can you do"):
        return "help"

    return None

#  INTENT IDENTIFICATION

def identify_intent(user_input, faqs):

    best_intent = None
    highest_score = 0
    tied = False

    # Search through all FAQs
    for faq in faqs:

        score = 0

        # Check every keyword
        for keyword in faq["keywords"]:

            keyword = normalize_input(str(keyword))

            if not keyword:
                continue

            # Match complete words or phrases
            pattern = r"\b" + re.escape(keyword) + r"\b"

            if re.search(pattern, user_input):
                score += 1

        # Find the intent with the highest score
        if score > highest_score:

            highest_score = score
            best_intent = faq["intent"]
            tied = False

        elif score > 0 and score == highest_score:

            if faq["intent"] != best_intent:
                tied = True

    # No matching keyword
    if highest_score == 0:
        return None

    # Avoid guessing when two intents have equal scores
    if tied:
        return None


#  RESPONSE GENERATION

def generate_response(intent, faqs):

    matching_faqs = []

    for faq in faqs:

        if faq["intent"] == intent:
            matching_faqs.append(faq["answer"])

    if matching_faqs:
        return random.choice(matching_faqs)

    return "Sorry, I could not find an answer."


def handle_message(user_input, faqs):

    # First check special commands
    command = identify_command(user_input)

    if command == "greeting":
        return "Hello! Welcome to our Customer Support. How can I help you?", False

    if command == "exit":
        return "Thank you for contacting us. Goodbye!", True

    if command == "help":
        return (
            "I can help you with business hours, operation, product FAQs"
            "project, submission, internship, and certification.",
            False,
        )

    # Identify customer intent
    intent = identify_intent(user_input, faqs)

    # Generate the appropriate response
    if intent:

        response = generate_response(intent, faqs)

    else:

        response = (
            "Sorry, I couldn't understand your question. "
            "Could you please rephrase it?"
        )

    return response, False

#CHATBOT MAIN FUNCTION
def chatbot():

    # Load the external dataset
    data = load_data(JSON_FILE)

    if data is None:
        return

    faqs = data["faqs"]

    bot_name = data.get("bot_name", "Customer Support Assistant")

    print("\n" + "=" * 50)
    print(f"Welcome to {bot_name}!")
    print("=" * 50)

    print("Type 'help' to see what I can do.")
    print("Type 'bye', 'exit' or 'quit' to stop.")

    # Continuous conversation
    while True:

        user_input = input("\nYou: ")

        # Normalize user message
        user_input = normalize_input(user_input)

        # Handle empty input
        if not user_input:
            print("Bot: Please enter a message.")
            continue

        # Get chatbot response
        response, should_exit = handle_message(user_input, faqs)

        print("Bot:", response)

        # Stop conversation when requested
        if should_exit:
            break

if __name__ == "__main__":

    chatbot()
