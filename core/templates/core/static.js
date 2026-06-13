document.addEventListener('DOMContentLoaded', () => {
    const modal = document.getElementById('challengeModal');
    const startBtn = document.getElementById('startChallengeBtn');
    const closeBtn = document.querySelector('.close-btn');
    const completeBtn = document.getElementById('completeChallengeBtn');

    // 1. Open Modal
    startBtn.addEventListener('click', () => {
        modal.style.display = 'block';
    });

    // 2. Close Modal
    closeBtn.addEventListener('click', () => {
        modal.style.display = 'none';
    });

    // Close modal if clicking outside of it
    window.addEventListener('click', (event) => {
        if (event.target == modal) {
            modal.style.display = 'none';
        }
    });

    // 3. Handle "Complete Challenge" with AJAX/Fetch
    completeBtn.addEventListener('click', async () => {
        completeBtn.textContent = 'Saving...';
        completeBtn.disabled = true;

        // Get CSRF token from the meta tag
        const csrfToken = document.querySelector('meta[name="csrf-token"]').content;

        try {
            const response = await fetch('/complete-challenge/', {
                method: 'POST',
                headers: {
                    'X-CSRFToken': csrfToken,
                    'Content-Type': 'application/json',
                    'X-Requested-With': 'XMLHttpRequest' // Tells Django this is an AJAX request
                },
                body: JSON.stringify({}) // Can add challenge_id here later
            });

            const data = await response.json();

            if (data.success) {
                // Update UI without reloading!
                document.getElementById('streak-count').textContent = `${data.new_streak} Days`;
                document.getElementById('xp-count').textContent = data.new_xp;
                
                completeBtn.textContent = '✅ Completed!';
                setTimeout(() => {
                    modal.style.display = 'none';
                    completeBtn.textContent = 'Mark as Complete (+10 XP)';
                    completeBtn.disabled = false;
                }, 1500);
            } else {
                alert(data.message || 'Error updating progress.');
                completeBtn.disabled = false;
            }
        } catch (error) {
            console.error('Error:', error);
            alert('Something went wrong. Please try again.');
            completeBtn.disabled = false;
        }
    });
});