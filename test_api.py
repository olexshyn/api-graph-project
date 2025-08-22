import unittest
import requests
import time
import random

# Set the base URL to match where the app is running
BASE_URL = "http://db:5000/api"

class TestApiGraph(unittest.TestCase):
    """A complete test suite for the API-Graph Flask application."""

    def setUp(self):
        # Clear existing data before each test (manual reset for now)
        # Note: Requires db.drop_all() and db.create_all() to be run manually or via a script
        self.notes = []
        self.tags = []
        self.notetags = []
        self.links = []

    # ... (previous imports and class definition) ...

    def test_create_tags(self):
        labels = [f"{label}_{int(time.time())}_{random.randint(1, 100)}" for label in ["work", "personal", "urgent", "ideas", "learning"]]
        for label in labels:
            response = requests.post(f"{BASE_URL}/tags", json={"label": label})
            self.assertEqual(response.status_code, 201, f"Failed to create tag {label}: {response.text}")
            data = response.json()
            self.assertIn("label", data)
            self.assertIn("id", data)  # Changed from "tag_id" to "id"
            self.tags.append(data["id"])

    def test_get_tags(self):
        for tag_id in self.tags:
            response = requests.get(f"{BASE_URL}/tags/{tag_id}")
            self.assertEqual(response.status_code, 200)
            data = response.json()
            self.assertEqual(data["id"], tag_id)

    def test_create_notes(self):
        for i in range(5):
            title = f"Note_{i+1}_{int(time.time())}_{random.randint(1, 100)}"
            body = f"Body of Note {i+1}"
            response = requests.post(f"{BASE_URL}/notes", json={"title": title, "body": body})
            self.assertEqual(response.status_code, 201, f"Failed to create note {title}: {response.text}")
            data = response.json()
            self.assertIn("title", data)
            self.assertIn("id", data)  # Changed from "note_id" to "id"
            self.notes.append(data["id"])

    def test_get_notes_list(self):
        response = requests.get(f"{BASE_URL}/notes")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn("items", data)
        self.assertGreater(len(data["items"]), 0)

    def test_get_single_note(self):
        if self.notes:
            note_id = self.notes[0]
            response = requests.get(f"{BASE_URL}/notes/{note_id}")
            self.assertEqual(response.status_code, 200)
            data = response.json()
            self.assertEqual(data["id"], note_id)

# ... (rest of the test methods, update "note_id" to "id" where applicable) ...

    def test_update_note(self):
        # Test updating a note's body
        if self.notes:
            note_id = self.notes[0]
            response = requests.put(f"{BASE_URL}/notes/{note_id}", json={"body": "Updated body text"})
            self.assertEqual(response.status_code, 200)
            data = response.json()
            self.assertEqual(data["body"], "Updated body text")

    def test_delete_note(self):
        # Test deleting a note
        if self.notes:
            note_id = self.notes[-1]
            response = requests.delete(f"{BASE_URL}/notes/{note_id}")
            self.assertEqual(response.status_code, 204)
            response = requests.get(f"{BASE_URL}/notes/{note_id}")
            self.assertEqual(response.status_code, 404)

    # ---------- NOTETAGS ----------
    def test_create_notetags(self):
        # Test creating notetags to link notes and tags
        if self.notes and self.tags:
            for note_id in self.notes[:2]:  # Limit to first two notes
                tag_id = random.choice(self.tags)
                response = requests.post(f"{BASE_URL}/notetags", json={"note_id": note_id, "tag_id": tag_id})
                self.assertEqual(response.status_code, 201, f"Failed to create notetag for note {note_id}: {response.text}")
                data = response.json()
                self.assertIn("notetag_id", data)
                self.notetags.append(data["notetag_id"])

    def test_get_notetag(self):
        # Test retrieving a notetag
        if self.notetags:
            response = requests.get(f"{BASE_URL}/notetags/{self.notetags[0]}")
            self.assertEqual(response.status_code, 200)
            data = response.json()
            self.assertEqual(data["notetag_id"], self.notetags[0])

    # ---------- LINKS ----------
    def test_create_links(self):
        # Test creating links between notes
        if len(self.notes) >= 2:
            for _ in range(2):  # Create a few links
                n1, n2 = random.sample(self.notes, 2)
                response = requests.post(f"{BASE_URL}/links", json={"source_note_id": n1, "target_note_id": n2})
                self.assertEqual(response.status_code, 201, f"Failed to create link between {n1} and {n2}: {response.text}")
                data = response.json()
                self.assertIn("link_id", data)
                self.links.append(data["link_id"])

    def test_get_link(self):
        # Test retrieving a link
        if self.links:
            response = requests.get(f"{BASE_URL}/links/{self.links[0]}")
            self.assertEqual(response.status_code, 200)
            data = response.json()
            self.assertEqual(data["link_id"], self.links[0])

    def test_get_links_of_note(self):
        # Test getting links for a note
        if self.notes:
            note_id = self.notes[0]
            response = requests.get(f"{BASE_URL}/notes/{note_id}/links")
            self.assertEqual(response.status_code, 200)
            data = response.json()
            self.assertIn("items", data)

    # ---------- SEARCH ----------
    def test_search_notes(self):
        # Test searching notes
        if self.notes:
            response = requests.get(f"{BASE_URL}/notes/search", params={"q": "Note"})
            self.assertEqual(response.status_code, 200)
            data = response.json()
            self.assertIn("items", data)

if __name__ == "__main__":
    unittest.main()