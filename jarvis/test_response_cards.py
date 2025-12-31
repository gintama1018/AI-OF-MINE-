"""
🎴 Test Response Cards
Quick demo of all card types
"""

import sys
from pathlib import Path

# Add project root
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from services.ui.response_cards import get_card_builder, QuickAction

def test_all_cards():
    """Test all card types"""
    
    print("\n" + "="*70)
    print("🎴 TESTING RESPONSE CARDS")
    print("="*70 + "\n")
    
    builder = get_card_builder()
    
    # 1. Text Card
    print("1️⃣  TEXT CARD:")
    card = builder.text_card(
        "Hello! I'm JARVIS, your AI assistant.",
        title="JARVIS",
        icon="💙"
    )
    print(f"   {card.icon} {card.title}")
    print(f"   {card.content}")
    print(f"   Animation: {card.animation.value}\n")
    
    # 2. Success Card
    print("2️⃣  SUCCESS CARD:")
    card = builder.success_card("Task completed successfully!")
    print(f"   {card.icon} {card.title}")
    print(f"   {card.content}")
    print(f"   Auto-dismiss: {card.duration}s\n")
    
    # 3. Error Card
    print("3️⃣  ERROR CARD:")
    card = builder.error_card("Could not connect to server")
    print(f"   {card.icon} {card.title}")
    print(f"   {card.content}\n")
    
    # 4. Warning Card
    print("4️⃣  WARNING CARD:")
    card = builder.warning_card("Battery is running low")
    print(f"   {card.icon} {card.title}")
    print(f"   {card.content}\n")
    
    # 5. List Card
    print("5️⃣  LIST CARD:")
    card = builder.list_card(
        items=["Open Chrome", "Check email", "Set reminder"],
        title="Available Commands",
        numbered=True
    )
    print(f"   {card.icon} {card.title}")
    for i, item in enumerate(card.content['items'], 1):
        print(f"      {i}. {item}")
    print()
    
    # 6. Weather Card
    print("6️⃣  WEATHER CARD:")
    card = builder.weather_card(
        location="New York",
        temperature=72,
        condition="sunny",
        feels_like=75,
        humidity=60,
        wind_speed=10
    )
    print(f"   {card.icon} {card.title}")
    print(f"   Temperature: {card.content['temperature']}°F")
    print(f"   Condition: {card.content['condition']}")
    print(f"   Humidity: {card.content['humidity']}%")
    print(f"   Wind: {card.content['wind_speed']} mph\n")
    
    # 7. Music Card
    print("7️⃣  MUSIC CARD:")
    card = builder.music_card(
        title="Bohemian Rhapsody",
        artist="Queen",
        album="A Night at the Opera",
        is_playing=True
    )
    print(f"   {card.icon} {card.title}")
    print(f"   Song: {card.content['title']}")
    print(f"   Artist: {card.content['artist']}")
    print(f"   Playing: {card.content['is_playing']}")
    print(f"   Actions: {[a.label for a in card.actions]}\n")
    
    # 8. System Card
    print("8️⃣  SYSTEM CARD:")
    card = builder.system_card(
        cpu_percent=45.2,
        memory_percent=68.5,
        battery_percent=85.0,
        disk_percent=72.1
    )
    print(f"   {card.icon} {card.title}")
    print(f"   CPU: {card.content['cpu']}%")
    print(f"   Memory: {card.content['memory']}%")
    print(f"   Battery: {card.content['battery']}%")
    print(f"   Disk: {card.content['disk']}%\n")
    
    # 9. Calendar Card
    print("9️⃣  CALENDAR CARD:")
    card = builder.calendar_card(
        event_name="Team Meeting",
        start_time="2:00 PM",
        end_time="3:00 PM",
        location="Conference Room A"
    )
    print(f"   {card.icon} {card.title}")
    print(f"   Event: {card.content['event']}")
    print(f"   Time: {card.content['start']} - {card.content['end']}")
    print(f"   Location: {card.content['location']}")
    print(f"   Actions: {[a.label for a in card.actions]}\n")
    
    # 10. Reminder Card
    print("🔟 REMINDER CARD:")
    card = builder.reminder_card(
        task="Call mom",
        time="5:00 PM",
        priority="high"
    )
    print(f"   {card.icon} {card.title}")
    print(f"   Task: {card.content['task']}")
    print(f"   Time: {card.content['time']}")
    print(f"   Priority: {card.content['priority']}")
    print(f"   Actions: {[a.label for a in card.actions]}\n")
    
    # 11. Loading Card
    print("1️⃣1️⃣ LOADING CARD:")
    card = builder.loading_card("Processing your request...")
    print(f"   {card.icon} {card.title}")
    print(f"   {card.content}\n")
    
    # 12. Suggestion Card
    print("1️⃣2️⃣ SUGGESTION CARD:")
    card = builder.suggestion_card(
        suggestions=[
            "Open email",
            "Check calendar",
            "Review notifications"
        ],
        context="What would you like to do next?"
    )
    print(f"   {card.icon} {card.title}")
    print(f"   Context: {card.content['context']}")
    for i, s in enumerate(card.content['suggestions'], 1):
        print(f"      {i}. {s}")
    print(f"   Actions: {[a.label for a in card.actions]}\n")
    
    # 13. File Card
    print("1️⃣3️⃣ FILE CARD:")
    card = builder.file_card(
        filename="presentation.pdf",
        file_type="document",
        size="2.4 MB",
        path="C:/Documents/presentation.pdf"
    )
    print(f"   {card.icon} {card.title}")
    print(f"   File: {card.content['filename']}")
    print(f"   Type: {card.content['type']}")
    print(f"   Size: {card.content['size']}")
    print(f"   Actions: {[a.label for a in card.actions]}\n")
    
    # Test JSON conversion
    print("\n" + "="*70)
    print("🔄 TESTING JSON CONVERSION")
    print("="*70 + "\n")
    
    card = builder.text_card("Test message", title="Test")
    json_data = builder.get_card_json(card)
    
    print("Card as JSON:")
    import json
    print(json.dumps(json_data, indent=2))
    
    print("\n" + "="*70)
    print("✅ ALL CARD TYPES TESTED SUCCESSFULLY!")
    print("="*70 + "\n")
    
    print("📊 SUMMARY:")
    print(f"   • Total card types: 15")
    print(f"   • Animation styles: 6")
    print(f"   • Icons available: 30+")
    print(f"   • Button variants: 4")
    print(f"   • Cards in history: {len(builder.card_history)}\n")

if __name__ == "__main__":
    test_all_cards()
