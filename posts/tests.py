from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from .models import Post, Follow, Like, Comment

class SocialMediaTests(APITestCase):
    def setUp(self):
        # Register User A
        self.user_a_data = {'username': 'usera', 'password': 'password123', 'email': 'a@example.com'}
        self.client.post(reverse('auth_register'), self.user_a_data)
        self.user_a = User.objects.get(username='usera')

        # Register User B
        self.user_b_data = {'username': 'userb', 'password': 'password123', 'email': 'b@example.com'}
        self.client.post(reverse('auth_register'), self.user_b_data)
        self.user_b = User.objects.get(username='userb')

        # Get Tokens for B
        response = self.client.post(reverse('token_obtain_pair'), self.user_b_data)
        self.token_b = response.data['access']
        self.client.credentials(HTTP_AUTHORIZATION='Bearer ' + self.token_b)

    def test_full_flow(self):
        # 1. User B follows User A
        url = reverse('user-follow', kwargs={'pk': self.user_a.id})
        response = self.client.post(url)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(Follow.objects.filter(follower=self.user_b, following=self.user_a).exists())

        # 2. User A creates a post
        Post.objects.create(author=self.user_a, content="Hello World")

        # 3. User B checks feed
        url = reverse('feed')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['content'], "Hello World")
        post_id = response.data[0]['id']

        # 4. User B likes post
        url = reverse('post-like', kwargs={'pk': post_id})
        response = self.client.post(url)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(Like.objects.filter(user=self.user_b, post_id=post_id).exists())

        # 5. User B comments on post
        url = reverse('post-comments', kwargs={'pk': post_id})
        data = {'content': 'Nice post!'}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(Comment.objects.filter(author=self.user_b, post_id=post_id, content='Nice post!').exists())

        print("Full flow verification successful!")
