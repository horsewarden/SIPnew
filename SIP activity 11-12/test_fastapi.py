import unittest
from uuid import UUID

from httpx import ASGITransport, AsyncClient

from quest_api import app, quests


class QuestApiTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self) -> None:
        quests.clear()

    async def test_create_and_get_quest(self) -> None:
        async with AsyncClient(
            transport=ASGITransport(app=app), base_url="http://test"
        ) as client:
            created = await client.post("/quests", json={"hearts": 2})

            self.assertEqual(created.status_code, 201)
            body = created.json()
            self.assertTrue(body["success"])
            quest_id = UUID(body["quest"]["quest_id"])
            self.assertEqual(body["quest"]["hearts"], 2)

            fetched = await client.get(f"/quests/{quest_id}")
            self.assertEqual(fetched.status_code, 200)
            self.assertEqual(fetched.json(), body["quest"])

    async def test_rejects_hearts_outside_range_and_non_integers(self) -> None:
        async with AsyncClient(
            transport=ASGITransport(app=app), base_url="http://test"
        ) as client:
            for hearts in (0, 4, 1.5, True):
                with self.subTest(hearts=hearts):
                    response = await client.post("/quests", json={"hearts": hearts})
                    self.assertEqual(response.status_code, 422)

    async def test_unknown_quest_returns_404(self) -> None:
        async with AsyncClient(
            transport=ASGITransport(app=app), base_url="http://test"
        ) as client:
            response = await client.get(
                "/quests/00000000-0000-0000-0000-000000000000"
            )

            self.assertEqual(response.status_code, 404)
            self.assertEqual(response.json()["detail"], "Quest not found")


if __name__ == "__main__":
    unittest.main()
