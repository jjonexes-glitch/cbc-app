from flask import Flask, render_template, request, redirect, url_for
from cbc_topics import cbc_topics

app = Flask(__name__)

# Allow iframe embedding (optional but required for embedding in dashboards)
@app.after_request
def set_frame_options(response):
    # Allow same-origin framing; change 'self' to your dashboard origin if needed
    response.headers['X-Frame-Options'] = 'SAMEORIGIN'
    response.headers['Content-Security-Policy'] = "frame-ancestors 'self'"
    return response

# Homepage: select grade & subject
@app.route('/')
def index():
    selected_grade = request.args.get('grade')
    selected_subject = request.args.get('subject')
    subjects_for_grade = list(cbc_topics[selected_grade].keys()) if selected_grade in cbc_topics else []

    return render_template(
        'index.html',
        cbc_topics=cbc_topics,
        selected_grade=selected_grade,
        selected_subject=selected_subject,
        subjects_for_grade=subjects_for_grade
    )

# Quiz page: show questions for selected grade & subject
@app.route('/quiz', methods=['GET', 'POST'])
def quiz():
    if request.method == 'GET':
        # GET: show questions
        grade = request.args.get('grade')
        subject = request.args.get('subject')

        if not grade or not subject or grade not in cbc_topics or subject not in cbc_topics[grade]:
            return redirect(url_for('index'))

        qa_list = cbc_topics[grade][subject]['questions_and_answers']
        return render_template('questions.html', grade=grade, subject=subject, questions=qa_list)

    # POST: calculate results
    grade = request.form.get('grade')
    subject = request.form.get('subject')
    qa_list = cbc_topics[grade][subject]['questions_and_answers']

    score = 0
    results = []

    for i, qa in enumerate(qa_list):
        student_answer = request.form.get(f'answer_{i}', '').strip().lower()
        correct_answer = qa['answer'].strip().lower()
        is_correct = student_answer == correct_answer
        if is_correct:
            score += 1
        results.append({
            'question': qa['question'],
            'your_answer': student_answer if student_answer else "No answer",
            'correct_answer': qa['answer'],
            'is_correct': is_correct
        })

    return render_template('quiz_results.html',
                           grade=grade,
                           subject=subject,
                           results=results,
                           score=score,
                           total=len(qa_list))


if __name__ == "__main__":
    app.run(debug=True)
