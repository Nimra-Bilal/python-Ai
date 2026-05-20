"""
============================================================
  AI STORY GENERATOR
  Project: AI-Based Story Generator using NLP
  Uses: Hugging Face Inference API (GPT-2 / text generation)
  Output: Saves story to a .txt file (opens in Notepad)
============================================================
"""

import requests
import json
import os
import datetime
import subprocess
import sys
import platform


# ── CONFIG ──────────────────────────────────────────────────────────────────
# Hugging Face Inference API (free, no GPU needed)
# Model: GPT-2 (open source, good for story generation)
HF_API_URL = "https://api-inference.huggingface.co/models/gpt2"

# If you have a Hugging Face account, paste your token here for better results.
# Get free token at: https://huggingface.co/settings/tokens
HF_TOKEN = ""   # leave empty for anonymous (rate-limited but works)

# Output folder for saved stories
OUTPUT_FOLDER = "generated_stories"


# ── GENRE PROMPTS ────────────────────────────────────────────────────────────
GENRE_STARTERS = {
    "fantasy":  "In a magical realm far beyond the mountains, where dragons soared and wizards roamed,",
    "horror":   "It was a dark and stormy night. No one dared to speak of what lurked in the shadows of the old mansion.",
    "romance":  "Their eyes met across the crowded room, and in that single moment, time seemed to stand still.",
    "sci-fi":   "The spaceship hurtled through the void of deep space at warp speed. On board, the crew braced for the unknown.",
    "adventure":"The ancient map had been hidden for centuries. Now, at last, the young explorer held it in trembling hands.",
    "mystery":  "The detective knelt beside the clue, eyes narrowing. Something about this case was very, very wrong.",
    "general":  "Once upon a time, in a world not so different from our own,"
}


# ── HELPER: BUILD THE PROMPT ─────────────────────────────────────────────────
def build_prompt(topic: str, characters: str, genre: str) -> str:
    """Combine user inputs into a rich story prompt."""
    starter = GENRE_STARTERS.get(genre.lower(), GENRE_STARTERS["general"])

    char_part = ""
    if characters.strip():
        char_part = f" The main characters are {characters}."

    prompt = (
        f"{starter}{char_part} "
        f"The story is about {topic}. "
        f"It begins: "
    )
    return prompt


# ── HELPER: CALL HUGGING FACE API ────────────────────────────────────────────
def generate_story_text(prompt: str, max_tokens: int = 300) -> str:
    """Send prompt to Hugging Face and return generated text."""
    headers = {"Content-Type": "application/json"}
    if HF_TOKEN:
        headers["Authorization"] = f"Bearer {HF_TOKEN}"

    payload = {
        "inputs": prompt,
        "parameters": {
            "max_new_tokens": max_tokens,
            "temperature": 0.85,          # creativity level
            "top_p": 0.92,
            "do_sample": True,
            "repetition_penalty": 1.3,    # avoids repetitive text
            "return_full_text": False      # return only new text
        }
    }

    print("\n  Connecting to AI model... please wait.")
    try:
        response = requests.post(HF_API_URL, headers=headers,
                                 data=json.dumps(payload), timeout=60)
        response.raise_for_status()
        result = response.json()

        # The API returns a list with one dict
        if isinstance(result, list) and "generated_text" in result[0]:
            return result[0]["generated_text"].strip()
        elif isinstance(result, dict) and "error" in result:
            return f"[API Error: {result['error']}]"
        else:
            return str(result)

    except requests.exceptions.ConnectionError:
        return "[Error: No internet connection. Please check your network.]"
    except requests.exceptions.Timeout:
        return "[Error: Request timed out. The model may be loading. Try again.]"
    except requests.exceptions.HTTPError as e:
        return f"[HTTP Error: {e}]"
    except Exception as e:
        return f"[Unexpected Error: {e}]"


# ── HELPER: FORMAT STORY INTO SECTIONS ──────────────────────────────────────
def format_story(title: str, genre: str, topic: str,
                 characters: str, raw_text: str) -> str:
    """Wrap the raw AI text into a nicely formatted story document."""

    # Split the raw text into roughly 3 parts (beginning / middle / ending)
    sentences = [s.strip() for s in raw_text.replace("\n", " ").split(".") if s.strip()]
    total = len(sentences)

    if total < 6:
        beginning = ". ".join(sentences) + "."
        middle = ""
        ending = ""
    else:
        third = total // 3
        beginning = ". ".join(sentences[:third]) + "."
        middle    = ". ".join(sentences[third:2*third]) + "."
        ending    = ". ".join(sentences[2*third:]) + "."

    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    story = f"""
{'='*60}
  AI STORY GENERATOR — Generated Story
{'='*60}

  Title    : {title}
  Genre    : {genre.capitalize()}
  Topic    : {topic}
  Characters: {characters if characters else 'Not specified'}
  Generated: {now}

{'─'*60}

  *** BEGINNING ***

  {beginning}

"""
    if middle:
        story += f"""  *** MIDDLE ***

  {middle}

"""
    if ending:
        story += f"""  *** ENDING ***

  {ending}

"""
    story += f"""{'─'*60}
  [Story generated by AI Story Generator — NLP Project]
{'='*60}
"""
    return story


# ── HELPER: SAVE TO FILE ─────────────────────────────────────────────────────
def save_story(story_text: str, title: str) -> str:
    """Save story to a .txt file and return the file path."""
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    # Clean title for filename
    safe_title = "".join(c if c.isalnum() or c in " _-" else "_" for c in title)
    safe_title = safe_title.strip().replace(" ", "_")
    timestamp  = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename   = f"{safe_title}_{timestamp}.txt"
    filepath   = os.path.join(OUTPUT_FOLDER, filename)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(story_text)

    return filepath


# ── HELPER: OPEN IN NOTEPAD / TEXT EDITOR ───────────────────────────────────
def open_in_notepad(filepath: str):
    """Open the saved file in the default text editor."""
    system = platform.system()
    try:
        if system == "Windows":
            os.startfile(filepath)          # opens with Notepad by default
        elif system == "Darwin":            # macOS
            subprocess.run(["open", filepath])
        else:                               # Linux
            subprocess.run(["xdg-open", filepath])
        print(f"\n  Story opened in your text editor!")
    except Exception as e:
        print(f"\n  Could not auto-open file: {e}")
        print(f"  You can open it manually at: {os.path.abspath(filepath)}")


# ── MAIN: USER INTERFACE ─────────────────────────────────────────────────────
def main():
    print()
    print("╔══════════════════════════════════════════════════════╗")
    print("║          AI STORY GENERATOR  (NLP Project)          ║")
    print("╚══════════════════════════════════════════════════════╝")
    print()
    print("  Powered by: GPT-2 via Hugging Face Inference API")
    print("  Output:     Saves story to a .txt file (opens in Notepad)")
    print()

    # ── Get user inputs ──────────────────────────────────────────────────────
    topic      = input("  Enter story topic (e.g. space adventure, lost treasure): ").strip()
    if not topic:
        topic = "a mysterious journey"

    characters = input("  Enter characters (optional, press Enter to skip): ").strip()

    print()
    print("  Available genres:")
    for g in GENRE_STARTERS:
        print(f"    • {g}")
    genre = input("  Choose genre (default: general): ").strip().lower()
    if genre not in GENRE_STARTERS:
        genre = "general"

    title = input("\n  Give your story a title (press Enter for auto-title): ").strip()
    if not title:
        title = f"A {genre.capitalize()} Story About {topic.title()}"

    length_choice = input("\n  Story length? [1] Short  [2] Medium  [3] Long (default: 2): ").strip()
    token_map = {"1": 150, "2": 300, "3": 500}
    max_tokens = token_map.get(length_choice, 300)

    # ── Build prompt and generate ────────────────────────────────────────────
    print("\n" + "─"*56)
    prompt    = build_prompt(topic, characters, genre)
    raw_text  = generate_story_text(prompt, max_tokens)

    # ── Format ───────────────────────────────────────────────────────────────
    story_doc = format_story(title, genre, topic, characters, raw_text)

    # ── Preview in terminal ──────────────────────────────────────────────────
    print("\n" + story_doc)

    # ── Save to file ─────────────────────────────────────────────────────────
    filepath = save_story(story_doc, title)
    print(f"\n  Story saved to: {os.path.abspath(filepath)}")

    # ── Open in Notepad ──────────────────────────────────────────────────────
    open_choice = input("\n  Open story in Notepad/text editor? (y/n, default y): ").strip().lower()
    if open_choice != "n":
        open_in_notepad(filepath)

    # ── Generate another? ────────────────────────────────────────────────────
    again = input("\n  Generate another story? (y/n): ").strip().lower()
    if again == "y":
        main()
    else:
        print("\n  Thank you for using AI Story Generator!")
        print("  Your stories are saved in: " + os.path.abspath(OUTPUT_FOLDER))
        print()


# ── ENTRY POINT ──────────────────────────────────────────────────────────────
if __name__ == "__main__":
    # Check for requests library
    try:
        import requests
    except ImportError:
        print("\n  Installing required library: requests")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "requests"])
        import requests

    main()