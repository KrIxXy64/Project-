import argparse
from analyzer import analyze_password
from wordlist_generator import generate_wordlist
import os

def main():
    parser = argparse.ArgumentParser(description="Password Strength Analyzer")
    parser.add_argument("--password", required=True)
    parser.add_argument("--inputs", nargs="+", required=True)
    parser.add_argument("--years", nargs="+", required=True)

    args = parser.parse_args()

    print("\n🔐 Password Analysis")
    analysis = analyze_password(args.password)

    print("Score (0–4):", analysis["score"])
    print("Estimated Crack Time:", analysis["crack_time"])

    if analysis["feedback"]["warning"]:
        print("Warning:", analysis["feedback"]["warning"])
    for tip in analysis["feedback"]["suggestions"]:
        print("Suggestion:", tip)

    wordlist = generate_wordlist(args.inputs, args.years)

    os.makedirs("output", exist_ok=True)
    with open("output/wordlist.txt", "w") as f:
        for word in wordlist:
            f.write(word + "\n")

    print("\n✅ Wordlist generated in output/wordlist.txt")
    print("Total words:", len(wordlist))

if __name__ == "__main__":
    main()
