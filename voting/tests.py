from django.test import TestCase
from django.contrib.auth.models import User
from .models import Election, Candidate, Vote
from django.utils import timezone
from datetime import timedelta

class VotingFlowTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user('testuser','t@e.com','password')
        self.user.voterprofile.is_verified = True
        self.user.voterprofile.save()
        now = timezone.now()
        self.election = Election.objects.create(title="College Poll", start_time=now - timedelta(hours=1), end_time=now + timedelta(hours=2), is_active=True)
        self.cand = Candidate.objects.create(election=self.election, name="Alice")

    def test_cast_vote(self):
        self.client.login(username='testuser', password='password')
        resp = self.client.post(f"/api/elections/{self.election.id}/vote/", {'candidate': self.cand.id}, content_type='application/json')
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(Vote.objects.filter(election=self.election, voter=self.user).count(), 1)


