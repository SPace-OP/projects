from flask import Flask, redirect, render_template, request, send_from_directory, session, url_for
import nltk

from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords

from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.text_rank import TextRankSummarizer


app = Flask(__name__)
app.secret_key="textsummar"

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/summery_type', methods=['GET', 'POST'])
def summery_type():

    summery_method = request.form.get('sum_method')
    userText = request.form.get('userText')

    if not summery_method:
        return "Please select a summarization method."

    if summery_method == "extractive":
        return redirect(url_for('Ex_summerize', userText=userText))

    if summery_method == "sumy":
        return redirect(url_for('sumy', userText=userText))

    return "Invalid summarization method."


@app.route('/make_summery', methods=['GET'])
def make_summery():
    summary_text=request.args.get('summary_text')
    return render_template('output.html',summary_text=summary_text)





@app.route('/Ex_summerize', methods=['GET','POST'])
def Ex_summerize():
    
    data=request.args.get('userText')

    stop_words=set(stopwords.words("english"))
    words=word_tokenize(data)

    freq_table={}
    for word in words:
        word=word.lower()
        if word in stop_words:
            continue
        if word in freq_table:
            freq_table[word]+=1
        else:
            freq_table[word]=1

    sentance_tokanize=sent_tokenize(data)
    sent_freq={}
    for sentance in sentance_tokanize:
        for word, freq in freq_table.items():
            if word in sentance.lower():
                if sentance in sent_freq:
                    sent_freq[sentance]+=freq
                else:
                    sent_freq[sentance]=freq

    sumvalues=0
    for sentance in sent_freq:
        sumvalues+=sent_freq[sentance]

    avarege=int(sumvalues/len(sent_freq))

    summary_text=''

    for sentance in sentance_tokanize:
        if(sentance in sent_freq) and (sent_freq[sentance]>(1.2*avarege)):
            summary_text+=""+sentance

        print(summary_text)
    return redirect(url_for('make_summery',summary_text=summary_text))

@app.route('/sumy',methods=['GET','POST'])
def sumy():

    text=request.args.get('userText')
    parser=PlaintextParser.from_string(text, Tokenizer("english"))

    summarizer=TextRankSummarizer()
    summary=summarizer(parser.document,2)
    summary_text=""
    for sentance in summary:
        summary_text+=str(sentance)

    print(summary_text)
    return redirect(url_for('make_summery',summary_text=summary_text))

if __name__ == '__main__':
    app.run(debug=True)