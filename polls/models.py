import datetime
from datetime import date 
from django.contrib import admin
from django.db import models
from django.utils import timezone


class Question(models.Model):
    # 1. Un-commented the fields so Django can find them again
    question_text = models.CharField(max_length=200)
    pub_date = models.DateTimeField('date published')

    def __str__(self):
        return self.question_text

    @admin.display(
        boolean=True,
        ordering="pub_date",
        description="Published recently?",
    )
    def was_published_recently(self):
        now = timezone.now()
        return now - datetime.timedelta(days=1) <= self.pub_date <= now


class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    # 2. Fixed the alignment of choice_text and votes (they used mixed tabs/spaces)
    choice_text = models.CharField(max_length=200)
    votes = models.IntegerField(default=0)

    def __str__(self):
        return self.choice_text


# You can leave your Blog, Author, and Entry models exactly as they are below...
