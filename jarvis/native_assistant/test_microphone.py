import speech_recognition as sr

print("Testing Microphone...")
print("="*60)

# List all microphones
print("\nAvailable Microphones:")
for index, name in enumerate(sr.Microphone.list_microphone_names()):
    print(f"  [{index}] {name}")

print("\n" + "="*60)
print("Testing default microphone...")
print("Speak now for 5 seconds!")
print("="*60 + "\n")

recognizer = sr.Recognizer()

# Show default settings
print(f"Default energy threshold: {recognizer.energy_threshold}")
print(f"Dynamic threshold: {recognizer.dynamic_energy_threshold}")
print(f"Pause threshold: {recognizer.pause_threshold}\n")

# Test recording
try:
    with sr.Microphone() as source:
        print("🔧 Adjusting for ambient noise (be quiet)...")
        recognizer.adjust_for_ambient_noise(source, duration=2)
        print(f"✅ Adjusted energy threshold: {recognizer.energy_threshold}")
        
        print("\n🎤 SPEAK NOW!")
        audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
        print("✅ Audio captured!")
        
        print("🔄 Converting to text...")
        text = recognizer.recognize_google(audio)
        print(f"\n✅ SUCCESS! Heard: '{text}'")
        
except sr.WaitTimeoutError:
    print("❌ TIMEOUT - No speech detected!")
    print("💡 Microphone might not be working")
except sr.UnknownValueError:
    print("❌ Could not understand audio")
    print("💡 Audio was captured but unclear")
except sr.RequestError as e:
    print(f"❌ API Error: {e}")
    print("💡 Check internet connection")
except Exception as e:
    print(f"❌ Error: {e}")

print("\n" + "="*60)
print("Test complete!")
