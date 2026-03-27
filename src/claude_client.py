import os
import anthropic


def generate_report(stats: dict) -> str:
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY not set in environment")

    client = anthropic.Anthropic(api_key=api_key)

    top_areas_text = "\n".join(
        f"  - Area {a['area']}: {a['trips']} trips"
        for a in stats.get("top_pickup_areas", [])
    )

    prompt = f"""You are a business analyst. Based on the following Chicago taxi trip statistics for 2023, write a concise business report (3-5 paragraphs). Focus on key insights, trends, and actionable recommendations.

Statistics:
- Total trips: {stats.get('total_trips', 'N/A'):,}
- Average fare: ${stats.get('avg_fare', 'N/A')}
- Average trip duration: {stats.get('avg_duration_minutes', 'N/A')} minutes
- Top pickup areas (by volume):
{top_areas_text}

Write the report in a professional tone suitable for a transportation company executive."""

    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}],
    )

    return message.content[0].text
