from flask import Flask, request, jsonify, send_from_directory
import requests
from bs4 import BeautifulSoup
import nltk
import re

app = Flask(__name__)

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/app.js')
def app_js():
    return send_from_directory('.', 'app.js')

import re

def get_case_text(citation):
    # Use regular expressions to extract the year and case number from the citation.
    match = re.search(r'\[(\d{4})\] HCA (\d+)', citation)
    if match:
        year = match.group(1)
        case_number = match.group(2)
        case_url = f"http://www.austlii.edu.au/au/cases/cth/HCA/{year}/{case_number}.html"
        
        print(f"Fetching case from: {case_url}")
        response = requests.get(case_url)

        if response.status_code == 200:
            soup = BeautifulSoup(response.content, 'html.parser')
            case_text = soup.get_text()
            return case_text
        else:
            print(f"Could not fetch case. Status code: {response.status_code}")
            return None
    else:
        print("Could not parse citation")
        return None

def analyze_case_text(case_text):
    sentences = nltk.sent_tokenize(case_text)

    facts = []
    issue = []
    holding = []
    reasoning = []

    for sentence in sentences:
        lower_sentence = sentence.lower()
        if 'facts' in lower_sentence:
            facts.append(sentence)
        if 'issue' in lower_sentence:
            issue.append(sentence)
        if 'held' in lower_sentence:
            holding.append(sentence)
        if 'reasoning' in lower_sentence:
            reasoning.append(sentence)

    return {
        'facts': ' '.join(facts),
        'issue': ' '.join(issue),
        'holding': ' '.join(holding),
        'reasoning': ' '.join(reasoning)
    }

@app.route('/brief', methods=['POST'])
def generate_brief():
    data = request.get_json()
    citation = data.get('citation')

    case_text = get_case_text(citation)

    if case_text:
        case_brief = analyze_case_text(case_text)
    else:
        case_brief = {
            'error': f'Could not find case with citation: {citation}'
        }

    return jsonify(case_brief)

if __name__ == '__main__':
    app.run(debug=True)