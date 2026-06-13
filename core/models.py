from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    total_xp = models.IntegerField(default=0)
    level = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.user.username}'s Profile (Level {self.level})"

class Challenge(models.Model):
    CATEGORY_CHOICES = [
        ('budget', '💰 Budgeting'),
        ('email', '📧 Email Etiquette'),
        ('time', '⏱️ Time Management'),
    ]
    title = models.CharField(max_length=100)
    description = models.TextField()
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES)
    xp_reward = models.IntegerField(default=10)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title

class Streak(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='streak')
    current_streak = models.IntegerField(default=0)
    longest_streak = models.IntegerField(default=0)
    last_activity_date = models.DateField(default=timezone.now)

    def __str__(self):
        return f"{self.user.username}'s Streak: {self.current_streak} days"

    def update_streak(self):
        """Logic to increment streak only if last activity was yesterday or today."""
        today = timezone.now().date()
        if self.last_activity_date == today:
            return False # Already completed today
        
        yesterday = today - timedelta(days=1)
        if self.last_activity_date == yesterday:
            self.current_streak += 1
        else:
            self.current_streak = 1 # Reset streak if a day was missed
            
        if self.current_streak > self.longest_streak:
            self.longest_streak = self.current_streak
            
        self.last_activity_date = today
        self.save()
        return True