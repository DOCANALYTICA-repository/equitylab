/**
 * EquityLab - Quiz System
 * Handles quiz rendering, submission, and feedback
 */

/**
 * Get quiz data for each section
 */
function getQuizData(section) {
    const quizzes = {
        'industry': [
            {
                question: "Why is understanding industry context important before analyzing a single company?",
                options: [
                    "It tells you which stock to buy",
                    "It helps distinguish company-specific performance from sector-wide trends",
                    "It guarantees higher returns",
                    "It eliminates all investment risk"
                ],
                correct: 1,
                explanation: "Industry context helps you understand if a company\'s performance is unique to them or part of a broader sector pattern. This distinction is crucial for informed analysis."
            },
            {
                question: "If a company\'s profit margin is 15% and the industry average is 12%, what does this suggest?",
                options: [
                    "The company will definitely outperform",
                    "The company has worse efficiency than peers",
                    "The company may have competitive advantages worth investigating",
                    "The industry average is incorrect"
                ],
                correct: 2,
                explanation: "A higher-than-average margin suggests potential competitive advantages like better cost control, pricing power, or operational efficiency — all worth deeper investigation."
            }
        ],
        'fundamental': [
            {
                question: "What does a high P/E ratio typically indicate?",
                options: [
                    "The stock is guaranteed to be overvalued",
                    "Investors expect higher growth or are willing to pay a premium",
                    "The company has low earnings",
                    "The stock price is about to crash"
                ],
                correct: 1,
                explanation: "A high P/E ratio often reflects investor expectations of future growth. It\'s not inherently good or bad — context matters, including industry norms and growth prospects."
            },
            {
                question: "If a company has high debt-to-equity ratio, what should you consider?",
                options: [
                    "Immediately avoid the stock",
                    "The industry norms and the company\'s ability to service debt",
                    "Only the current stock price",
                    "It doesn\'t matter for analysis"
                ],
                correct: 1,
                explanation: "High debt isn\'t automatically bad. Capital-intensive industries often carry more debt. The key is whether the company can service it and how it compares to industry peers."
            },
            {
                question: "What does ROE (Return on Equity) measure?",
                options: [
                    "How much revenue the company generates",
                    "How efficiently a company uses shareholder equity to generate profit",
                    "The company\'s stock price performance",
                    "The total value of company assets"
                ],
                correct: 1,
                explanation: "ROE shows how effectively management is using shareholders\' equity to generate profits. Higher ROE (relative to industry) can indicate efficient management and strong competitive position."
            }
        ],
        'technical': [
            {
                question: "What does a moving average crossover signal represent?",
                options: [
                    "A guaranteed buy or sell signal",
                    "A potential change in price trend direction",
                    "The exact future price",
                    "The company\'s financial health"
                ],
                correct: 1,
                explanation: "Moving average crossovers are used to identify potential trend changes. They\'re indicators, not guarantees — traders use them as one of many tools to inform decisions."
            },
            {
                question: "If RSI is above 70, what does this suggest?",
                options: [
                    "The stock is guaranteed to fall",
                    "The stock may be overbought, worth monitoring for reversal",
                    "You should immediately sell",
                    "The stock will keep rising forever"
                ],
                correct: 1,
                explanation: "RSI above 70 suggests potential overbought conditions — meaning momentum may be unsustainable. However, strong trends can stay overbought for extended periods. It\'s a signal to watch, not a trading command."
            }
        ]
    };
    
    return quizzes[section] || [];
}

/**
 * Render quiz section with multiple choice questions
 */
function renderQuiz(sectionName, questions, isDedicatedQuizPage = false) {
    if (!questions || !Array.isArray(questions) || questions.length === 0) {
        return '';
    }

    if (!isDedicatedQuizPage) {
        // Only render quiz on dedicated quiz pages
        return "";
    }
    
    let html = '<div class="quiz-section">';
    html += '<h6>📝 Test Your Understanding</h6>';
    
    questions.forEach((quiz, index) => {
        const quizId = `quiz_${sectionName}_${index}`;
        html += `<div class="quiz-question" id="${quizId}">`;
        html += `<div class="quiz-question-text">${escapeHtml(quiz.question)}</div>`;
        html += '<div class="quiz-options">';
        
        quiz.options.forEach((option, optIndex) => {
            const optionId = `${quizId}_opt_${optIndex}`;
            html += `\n                <div class="quiz-option" data-quiz-id="${quizId}">\n                    <input \n                        type="radio" \n                        name="${quizId}" \n                        id="${optionId}" \n                        value="${optIndex}"\n                        onchange="submitQuizAnswer('${sectionName}', ${index}, ${optIndex}, ${quiz.correct}, this)"\n                    >\n                    <label for="${optionId}">${escapeHtml(option)}</label>\n                </div>\n            `;
        });
        
        html += '</div>';
        html += `<div class="quiz-feedback" id="${quizId}_feedback"></div>`;
        html += '</div>';
    });
    
    html += '</div>';
    return html;
}

/**
 * Submit quiz answer and show feedback
 */
function submitQuizAnswer(section, questionId, selectedAnswer, correctAnswer, element) {
    const quizId = `quiz_${section}_${questionId}`;
    const feedbackDiv = document.getElementById(`${quizId}_feedback`);
    const questionDiv = document.getElementById(quizId);
    
    // Disable all options for this question
    const options = questionDiv.querySelectorAll('input[type="radio"]');
    options.forEach(opt => opt.disabled = true);
    
    // Get quiz question data
    const quizDataList = getQuizData(section);
    const quizData = quizDataList[questionId];
    const isCorrect = (selectedAnswer === correctAnswer);
    
    // Send to backend
    fetch('/api/submit-quiz', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            section: section,
            question_id: questionId,
            answer: selectedAnswer,
            correct: correctAnswer
        })
    }).catch(err => console.log('Quiz tracking error:', err));
    
    // Show feedback
    if (isCorrect) {
        feedbackDiv.className = 'quiz-feedback quiz-correct';
        feedbackDiv.innerHTML = `\n            <div class="feedback-icon">✓</div>\n            <div class="feedback-text">\n                <strong>Correct!</strong><br>\n                ${escapeHtml(quizData.explanation)}\n            </div>\n        `;
    } else {
        feedbackDiv.className = 'quiz-feedback quiz-incorrect';
        feedbackDiv.innerHTML = `\n            <div class="feedback-icon">✗</div>\n            <div class="feedback-text">\n                <strong>Not quite.</strong><br>\n                ${escapeHtml(quizData.explanation)}\n            </div>\n        `;
    }
}
