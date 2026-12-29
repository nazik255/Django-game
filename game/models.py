from django.db import models


class Game(models.Model):
    secret = models.CharField(max_length=4)
    history = models.JSONField(default=list, blank=True)
    win = models.BooleanField(default=False)

    def __str__(self):
        return f"Гра #{self.id} (перемога: {self.win}, спроб: {len(self.history)})"