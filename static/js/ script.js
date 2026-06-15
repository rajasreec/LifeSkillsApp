document.addEventListener('DOMContentLoaded', () => {
    const modal = document.getElementById('challengeModal');
    const startBtn = document.getElementById('startChallengeBtn');
    const closeBtn = document.querySelector('.close-btn');
    const optionBtns = document.querySelectorAll('.option-btn');
    const feedbackMsg = document.getElementById('feedbackMessage');

    // 1. Open/Close Modal Logic
    if (startBtn) startBtn.addEventListener('click', () => { modal.style.display = 'block'; feedbackMsg.textContent = ''; });
    if (closeBtn) closeBtn.addEventListener('click', () => { modal.style.display = 'none'; });
    window.addEventListener('click', (event) => { if (event.target == modal) modal.style.display = 'none'; });

    // 2. Handle Option Clicks (The Quiz Logic)
    optionBtns.forEach(btn => {
        btn.addEventListener('click', async () => {
            const challengeId = btn.getAttribute('data-id');
            const selectedAnswer = btn.getAttribute('data-answer');
            const csrfToken = document.querySelector('meta[name="csrf-token"]').content;

            // Disable buttons while checking
            optionBtns.forEach(b => b.disabled = true);
            feedbackMsg.textContent = 'Checking...';
            feedbackMsg.className = 'feedback-text';

            try {
                const response = await fetch('/check-answer/', {
                    method: 'POST',
                    headers: {
                        'X-CSRFToken': csrfToken,
                        'Content-Type': 'application/json',
                        'X-Requested-With': 'XMLHttpRequest'
                    },
                    body: JSON.stringify({ 
                        challenge_id: parseInt(challengeId), 
                        selected_answer: selectedAnswer 
                    })
                });

                const data = await response.json();

                if (data.success) {
                    // 🎉 CORRECT ANSWER!
                    feedbackMsg.textContent = data.message;
                    feedbackMsg.classList.add('success');
                    
                    // Update the dashboard numbers instantly
                    document.getElementById('streak-count').textContent = `${data.new_streak} Days`;
                    document.getElementById('xp-count').textContent = data.new_xp;
                    
                    // Wait 2 seconds, then reload to get a NEW challenge
                    setTimeout(() => {
                        window.location.reload(); 
                    }, 2000);
                } else {
                    // ❌ WRONG ANSWER
                    feedbackMsg.textContent = data.message;
                    feedbackMsg.classList.add('error');
                    
                    // Re-enable buttons so they can try again
                    setTimeout(() => {
                        optionBtns.forEach(b => b.disabled = false);
                    }, 1000);
                }
            } catch (error) {
                console.error('Error:', error);
                feedbackMsg.textContent = 'An error occurred.';
                optionBtns.forEach(b => b.disabled = false);
            }
        });
    });
});