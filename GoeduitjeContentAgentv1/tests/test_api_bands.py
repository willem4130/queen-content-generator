"""Test API endpoints for bands CRUD operations."""

import asyncio
import logging

import httpx

# Configure logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

API_BASE = "http://localhost:8004/api/v1"


async def test_band_crud():
    """Test full CRUD operations for bands."""
    async with httpx.AsyncClient() as client:
        logger.info("=" * 60)
        logger.info("Testing Band CRUD Operations")
        logger.info("=" * 60)

        # 1. Create a band
        logger.info("\n1. Creating a new band...")
        band_data = {
            "name": "Queen Forever",
            "tribute_to": "Queen",
            "bio": "De ultieme Queen tribute band uit Nederland",
            "tone_of_voice": {
                "style": "energetic",
                "personality": "engaging",
                "formality": "casual",
            },
        }

        response = await client.post(f"{API_BASE}/bands/", json=band_data)
        if response.status_code in [200, 201]:
            band = response.json()
            band_id = band["id"]
            logger.info(f"✅ Band created successfully with ID: {band_id}")
            logger.info(f"   Name: {band['name']}")
            logger.info(f"   Tribute to: {band['tribute_to']}")
        else:
            logger.error(
                f"❌ Failed to create band: {response.status_code} - {response.text}"
            )
            return False

        # 2. Get the band
        logger.info(f"\n2. Fetching band with ID {band_id}...")
        response = await client.get(f"{API_BASE}/bands/{band_id}")
        if response.status_code == 200:
            band = response.json()
            logger.info("✅ Band retrieved successfully")
            logger.info(f"   Bio: {band['bio'][:100]}...")
        else:
            logger.error(f"❌ Failed to get band: {response.status_code}")
            return False

        # 3. Update the band
        logger.info(f"\n3. Updating band {band_id}...")
        update_data = {
            "bio": "Queen Forever is de ultieme Queen tribute band uit Nederland. Met spectaculaire shows brengen we de muziek van Queen tot leven!",
            "tone_of_voice": {
                "style": "enthusiastic",
                "personality": "warm",
                "formality": "professional",
            },
        }

        response = await client.patch(f"{API_BASE}/bands/{band_id}", json=update_data)
        if response.status_code == 200:
            band = response.json()
            logger.info("✅ Band updated successfully")
            logger.info(f"   New bio: {band['bio'][:100]}...")
        else:
            logger.error(f"❌ Failed to update band: {response.status_code}")
            return False

        # 4. Add websites
        logger.info(f"\n4. Adding websites to band {band_id}...")
        websites = [
            {"website_type": "website", "url": "https://www.queenforever.nl"},
            {"website_type": "facebook", "url": "https://facebook.com/queenforevernl"},
            {
                "website_type": "instagram",
                "url": "https://instagram.com/queenforevernl",
            },
        ]

        for site in websites:
            response = await client.post(
                f"{API_BASE}/bands/{band_id}/websites/", json=site
            )
            if response.status_code in [200, 201]:
                logger.info(f"   ✅ Added {site['website_type']}: {site['url']}")
            else:
                logger.error(
                    f"   ❌ Failed to add {site['website_type']}: {response.status_code}"
                )

        # 5. List all bands
        logger.info("\n5. Listing all bands...")
        response = await client.get(f"{API_BASE}/bands")
        if response.status_code == 200:
            bands = response.json()
            logger.info(f"✅ Found {len(bands)} band(s)")
            for b in bands:
                logger.info(f"   - {b['name']} (ID: {b['id']})")
        else:
            logger.error(f"❌ Failed to list bands: {response.status_code}")
            return False

        # 6. Delete the band
        logger.info(f"\n6. Deleting band {band_id}...")
        response = await client.delete(f"{API_BASE}/bands/{band_id}")
        if response.status_code == 204:
            logger.info("✅ Band deleted successfully")
        else:
            logger.error(f"❌ Failed to delete band: {response.status_code}")
            return False

        # 7. Verify deletion
        logger.info(f"\n7. Verifying band {band_id} is deleted...")
        response = await client.get(f"{API_BASE}/bands/{band_id}")
        if response.status_code == 404:
            logger.info("✅ Band not found (as expected)")
        else:
            logger.error(f"❌ Band still exists: {response.status_code}")
            return False

        return True


async def test_multiple_bands():
    """Test creating and managing multiple bands."""
    async with httpx.AsyncClient() as client:
        logger.info("\n" + "=" * 60)
        logger.info("Testing Multiple Bands")
        logger.info("=" * 60)

        bands_data = [
            {
                "name": "The Beatles Revival",
                "tribute_to": "The Beatles",
                "bio": "Bringing back the magic of the Fab Four",
            },
            {
                "name": "Rolling Stones Experience",
                "tribute_to": "Rolling Stones",
                "bio": "Rock and roll like it's 1969",
            },
            {
                "name": "Pink Floyd Tribute",
                "tribute_to": "Pink Floyd",
                "bio": "The psychedelic experience continues",
            },
        ]

        created_ids = []

        # Create bands
        logger.info("\nCreating multiple bands...")
        for band_data in bands_data:
            response = await client.post(f"{API_BASE}/bands/", json=band_data)
            if response.status_code in [200, 201]:
                band = response.json()
                created_ids.append(band["id"])
                logger.info(f"   ✅ Created: {band['name']} (ID: {band['id']})")
            else:
                logger.error(f"   ❌ Failed to create {band_data['name']}")

        # List all bands
        logger.info("\nListing all bands...")
        response = await client.get(f"{API_BASE}/bands")
        if response.status_code == 200:
            bands = response.json()
            logger.info(f"✅ Total bands: {len(bands)}")

        # Clean up
        logger.info("\nCleaning up test data...")
        for band_id in created_ids:
            response = await client.delete(f"{API_BASE}/bands/{band_id}")
            if response.status_code == 204:
                logger.info(f"   ✅ Deleted band ID: {band_id}")

        return len(created_ids) == len(bands_data)


async def main():
    """Run all tests."""
    tests = [
        ("Band CRUD Operations", test_band_crud),
        ("Multiple Bands Management", test_multiple_bands),
    ]

    results = []
    for test_name, test_func in tests:
        try:
            success = await test_func()
            results.append((test_name, success))
            status = "✅ PASSED" if success else "❌ FAILED"
            logger.info(f"\n{test_name}: {status}")
        except Exception as e:
            logger.error(f"\n{test_name}: ❌ ERROR - {e}")
            results.append((test_name, False))

    # Summary
    logger.info("\n" + "=" * 60)
    logger.info("TEST SUMMARY")
    logger.info("=" * 60)
    for test_name, success in results:
        status = "✅ PASSED" if success else "❌ FAILED"
        logger.info(f"{test_name}: {status}")

    passed = sum(1 for _, s in results if s)
    total = len(results)
    logger.info(f"\nTotal: {passed}/{total} tests passed")

    return passed == total


if __name__ == "__main__":
    import sys

    success = asyncio.run(main())
    sys.exit(0 if success else 1)
