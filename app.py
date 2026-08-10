from flask import Flask, redirect, render_template, request, url_for
import nltk

from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords

from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.text_rank import TextRankSummarizer


# --------------------------------------------------
# NLTK DATA
# --------------------------------------------------

# Make sure required NLTK resources are available
nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("stopwords")


# --------------------------------------------------
# FLASK APP
# --------------------------------------------------

app = Flask(__name__)

app.secret_key = "textsummar"


# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

@app.route("/")
def index():
    return render_template("index.html")


# --------------------------------------------------
# SELECT SUMMARIZATION METHOD
# --------------------------------------------------

@app.route("/summery_type", methods=["GET", "POST"])
def summery_type():

    summery_method = request.form.get("sum_method")
    user_text = request.form.get("userText", "")

    # Check whether text was provided
    if not user_text.strip():
        return "Please enter some text to summarize."

    # Check whether method was selected
    if not summery_method:
        return "Please select a summarization method."

    # Extractive summarization
    if summery_method == "extractive":
        return redirect(
            url_for(
                "Ex_summerize",
                userText=user_text
            )
        )

    # TextRank summarization
    if summery_method == "sumy":
        return redirect(
            url_for(
                "sumy",
                userText=user_text
            )
        )

    return "Invalid summarization method."


# --------------------------------------------------
# OUTPUT PAGE
# --------------------------------------------------

@app.route("/make_summery", methods=["GET"])
def make_summery():

    summary_text = request.args.get("summary_text", "")

    return render_template(
        "output.html",
        summary_text=summary_text
    )


# --------------------------------------------------
# EXTRACTIVE SUMMARIZATION
# --------------------------------------------------

@app.route("/Ex_summerize", methods=["GET", "POST"])
def Ex_summerize():

    data = request.args.get("userText", "")

    # Check input
    if not data.strip():
        return redirect(
            url_for(
                "make_summery",
                summary_text="No text was provided."
            )
        )

    # --------------------------------------------------
    # Tokenize words
    # --------------------------------------------------

    stop_words = set(stopwords.words("english"))

    words = word_tokenize(data)

    # --------------------------------------------------
    # Calculate word frequency
    # --------------------------------------------------

    frequency_table = {}

    for word in words:

        word = word.lower()

        # Ignore stopwords
        if word in stop_words:
            continue

        # Ignore punctuation
        if not word.isalnum():
            continue

        if word in frequency_table:
            frequency_table[word] += 1
        else:
            frequency_table[word] = 1

    # --------------------------------------------------
    # Tokenize sentences
    # --------------------------------------------------

    sentences = sent_tokenize(data)

    # If there are not enough sentences
    if len(sentences) <= 1:

        return redirect(
            url_for(
                "make_summery",
                summary_text=data
            )
        )

    # --------------------------------------------------
    # Calculate sentence scores
    # --------------------------------------------------

    sentence_scores = {}

    for sentence in sentences:

        sentence_lower = sentence.lower()

        for word, frequency in frequency_table.items():

            if word in sentence_lower:

                if sentence in sentence_scores:
                    sentence_scores[sentence] += frequency
                else:
                    sentence_scores[sentence] = frequency

    # --------------------------------------------------
    # Handle case where no sentence received a score
    # --------------------------------------------------

    if not sentence_scores:

        return redirect(
            url_for(
                "make_summery",
                summary_text="Unable to generate a summary from the provided text."
            )
        )

    # --------------------------------------------------
    # Calculate average sentence score
    # --------------------------------------------------

    total_score = sum(sentence_scores.values())

    average_score = total_score / len(sentence_scores)

    # --------------------------------------------------
    # Select important sentences
    # --------------------------------------------------

    summary_sentences = []

    for sentence in sentences:

        if sentence in sentence_scores:

            # Use 80% of average instead of 120%
            # This prevents an empty summary
            if sentence_scores[sentence] >= 0.8 * average_score:

                summary_sentences.append(sentence)

    # --------------------------------------------------
    # Create final summary
    # --------------------------------------------------

    summary_text = " ".join(summary_sentences)

    # Fallback if summary is empty
    if not summary_text.strip():

        # Select the highest scoring sentence
        best_sentence = max(
            sentence_scores,
            key=sentence_scores.get
        )

        summary_text = best_sentence

    # --------------------------------------------------
    # Send summary to output page
    # --------------------------------------------------

    return redirect(
        url_for(
            "make_summery",
            summary_text=summary_text
        )
    )


# --------------------------------------------------
# SUMY TEXTRANK SUMMARIZATION
# --------------------------------------------------

@app.route("/sumy", methods=["GET", "POST"])
def sumy():

    text = request.args.get("userText", "")

    # Check input
    if not text.strip():

        return redirect(
            url_for(
                "make_summery",
                summary_text="No text was provided."
            )
        )

    # --------------------------------------------------
    # Create Sumy parser
    # --------------------------------------------------

    try:

        parser = PlaintextParser.from_string(
            text,
            Tokenizer("english")
        )

        # --------------------------------------------------
        # Create TextRank summarizer
        # --------------------------------------------------

        summarizer = TextRankSummarizer()

        # Generate summary
        summary = summarizer(
            parser.document,
            2
        )

        # --------------------------------------------------
        # Convert summary sentences to text
        # --------------------------------------------------

        summary_text = " ".join(
            str(sentence)
            for sentence in summary
        )

        # --------------------------------------------------
        # Fallback
        # --------------------------------------------------

        if not summary_text.strip():

            sentences = sent_tokenize(text)

            if sentences:
                summary_text = sentences[0]
            else:
                summary_text = text

    except Exception as e:

        print("TextRank Error:", e)

        summary_text = (
            "Unable to generate the summary. "
            "Please try again with more text."
        )

    # --------------------------------------------------
    # Send summary to output page
    # --------------------------------------------------

    return redirect(
        url_for(
            "make_summery",
            summary_text=summary_text
        )
    )


# --------------------------------------------------
# RUN APPLICATION
# --------------------------------------------------

if __name__ == "__main__":

    app.run(
        debug=True
    )