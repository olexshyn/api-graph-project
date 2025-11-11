import unittest
import requests
import time
import random

BASE_URL = "http://localhost:5000/api"


class TestApiGraph(unittest.TestCase):
    """Test suite for the API-Graph Flask application."""

    def setUp(self):
        self.notes = []
        self.tags = []
        self.notetags = []
        self.links = []

    def test_01_create_tags(self):
        labels = [
            f"{label}_{int(time.time())}_{random.randint(1, 100)}"
            for label in ["work", "personal", "urgent", "ideas", "learning"]
        ]
        for label in labels:
            response = requests.post(f"{BASE_URL}/tags", json={"label": label})
            self.assertEqual(
                response.status_code, 201, f"Failed to create tag {label}: {response.text}"
            )
            data = response.json()
            self.assertIn("label", data)
            self.assertIn("id", data)  # <- matches models
            self.tags.append(data["id"])

    def test_02_create_notes(self):
        for i in range(5):
            title = f"Note_{i+1}_{int(time.time())}_{random.randint(1, 100)}"
            body = f"Body of Note {i+1}"
            response = requests.post(f"{BASE_URL}/notes", json={"title": title, "body": body})
            self.assertEqual(
                response.status_code, 201, f"Failed to create note {title}: {response.text}"
            )
            data = response.json()
            self.assertIn("title", data)
            self.assertIn("id", data)  # <- matches models
            self.notes.append(data["id"])

    def test_03_get_notes_list(self):
        response = requests.get(f"{BASE_URL}/notes")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn("items", data)
        self.assertGreater(len(data["items"]), 0)

    def test_04_get_single_note(self):
        if self.notes:
            note_id = self.notes[0]
            response = requests.get(f"{BASE_URL}/notes/{note_id}")
            self.assertEqual(response.status_code, 200)
            data = response.json()
            self.assertEqual(data["id"], note_id)

    def test_05_update_note(self):
        if self.notes:
            note_id = self.notes[0]
            response = requests.put(f"{BASE_URL}/notes/{note_id}", json={"body": "Updated body text"})
            self.assertEqual(response.status_code, 200)
            data = response.json()
            self.assertEqual(data["body"], "Updated body text")

    def test_06_create_notetags(self):
        if self.notes and self.tags:
            for note_id in self.notes[:2]:
                tag_id = random.choice(self.tags)
                response = requests.post(f"{BASE_URL}/notetags", json={"note_id": note_id, "tag_id": tag_id})
                self.assertEqual(
                    response.status_code, 201, f"Failed to create notetag for note {note_id}: {response.text}"
                )
                data = response.json()
                self.assertIn("notetag_id", data)  # <- models return notetag_id
                self.notetags.append(data["notetag_id"])

    def test_07_get_notetag(self):
        if self.notetags:
            response = requests.get(f"{BASE_URL}/notetags/{self.notetags[0]}")
            self.assertEqual(response.status_code, 200)
            data = response.json()
            self.assertEqual(data["notetag_id"], self.notetags[0])

    def test_08_create_links(self):
        if len(self.notes) >= 2:
            for _ in range(2):
                n1, n2 = random.sample(self.notes, 2)
                response = requests.post(f"{BASE_URL}/links", json={"source_note_id": n1, "target_note_id": n2})
                self.assertEqual(
                    response.status_code, 201,
                    f"Failed to create link between {n1} and {n2}: {response.text}"
                )
                data = response.json()
                self.assertIn("id", data)  # <- models return id, not link_id
                self.links.append(data["id"])

    def test_09_get_link(self):
        if self.links:
            response = requests.get(f"{BASE_URL}/links/{self.links[0]}")
            self.assertEqual(response.status_code, 200)
            data = response.json()
            self.assertEqual(data["id"], self.links[0])

    def test_10_get_links_of_note(self):
        if self.notes:
            note_id = self.notes[0]
            response = requests.get(f"{BASE_URL}/notes/{note_id}/links")
            self.assertEqual(response.status_code, 200)
            data = response.json()
            self.assertIn("items", data)

    def test_11_search_notes(self):
        if self.notes:
            response = requests.get(f"{BASE_URL}/notes/search", params={"q": "Note"})
            self.assertEqual(response.status_code, 200)
            data = response.json()
            self.assertIn("items", data)

    def test_12_delete_note_preserve_tags(self):
        """Deleting a note should NOT delete its tags (only the relationship)."""
        if self.notes and self.tags:
            note_id = self.notes[-1]
            # Attach a tag to the note
            tag_id = self.tags[0]
            requests.post(f"{BASE_URL}/notetags", json={"note_id": note_id, "tag_id": tag_id})
            
            # Delete the note
            response = requests.delete(f"{BASE_URL}/notes/{note_id}")
            self.assertEqual(response.status_code, 204)

            # Verify the note is gone
            response = requests.get(f"{BASE_URL}/notes/{note_id}")
            self.assertEqual(response.status_code, 404)

            # Verify the tag still exists
            response = requests.get(f"{BASE_URL}/tags/{tag_id}")
            self.assertEqual(response.status_code, 200)
            data = response.json()
            self.assertEqual(data["id"], tag_id)


if __name__ == "__main__":
    unittest.main()
