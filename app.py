from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Example CBC topics structure (make sure yours follows this format)
cbc_topics = {
    "Grade 1": {
        "Math": {
            "questions_and_answers": [
                {"question": "2 + 2", "answer": "4"},
                {"question": "5 - 3", "answer": "2"}
            ]
        },
        "English": {
            "questions_and_answers": [
                {"question": "Opposite of hot?", "answer": "cold"}
            ]
        }
    }
}

@app.route('/quiz', methods=['POST'])
def quiz():
    grade = request.form.get('grade')
    subject = request.form.get('subject')

    # ✅ Defensive checks to avoid KeyErrors
    if not grade or not subject:
        return "Invalid submission. Grade and subject are required.", 400

    if grade not in cbc_topics or subject not in cbc_topics[grade]:
        return "Invalid grade or subject.", 400

    qa_list = cbc_topics[grade][subject].get('questions_and_answers', [])

    score = 0
    total = len(qa_list)
    results = []

    for i, qa in enumerate(qa_list):
        # ✅ Default empty string prevents NoneType.strip() errors
        student_answer = request.form.get(f'answer_{i}', "").strip().lower()
        correct_answer = qa['answer'].strip().lower()
        is_correct = student_answer == correct_answer
        if is_correct:
            score += 1
        results.append({
            'question': qa['question'],
            'your_answer': student_answer,
            'correct_answer': qa['answer'],
            'is_correct': is_correct
        })

    return render_template(
        'quiz_results.html',
        grade=grade,
        subject=subject,
        results=results,
        score=score,
        total=total
    )