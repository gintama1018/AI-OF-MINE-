import speech_recognition as sr
import time

print("="*60)
print("MICROPHONE DIAGNOSTIC TEST")
print("="*60)

# Test with explicit microphone selection
recognizer = sr.Recognizer()

# Lower energy threshold for more sensitivity
recognizer.energy_threshold = 200  # Lower = more sensitive
recognizer.dynamic_energy_threshold = True
recognizer.pause_threshold = 0.8

print(f"\nSettings:")
print(f"  Energy threshold: {recognizer.energy_threshold}")
print(f"  Dynamic: {recognizer.dynamic_energy_threshold}")
print(f"  Pause threshold: {recognizer.pause_threshold}")

# Try Microphone Array (most likely to work)
print("\n" + "="*60)
print("Testing with Microphone Array...")
print("="*60)

try:
    # Use device index 1 (Microphone Array)
    with sr.Microphone(device_index=1) as source:
        print("\n🔧 Calibrating (be quiet for 2 seconds)...")
        recognizer.adjust_for_ambient_noise(source, duration=2)
        print(f"✅ Energy threshold adjusted to: {recognizer.energy_threshold}")
        
        print("\n" + "="*60)
        print("🎤 SPEAK LOUDLY AND CLEARLY NOW!")
        print("Say: 'HELLO JARVIS' or 'TESTING ONE TWO THREE'")
        print("="*60 + "\n")
        
        # Listen with timeout
        audio = recognizer.listen(source, timeout=8, phrase_time_limit=5)
        print("✅ Audio captured successfully!")
        
        print("\n🔄 Converting to text...")
        try:
            text = recognizer.recognize_google(audio)
            print(f"\n✅ ✅ ✅ SUCCESS! ✅ ✅ ✅")
            print(f"Heard: '{text}'")
        except sr.UnknownValueError:
            print("\n❌ Google couldn't understand")
            print("💡 Try speaking LOUDER and CLEARER")
            print("💡 Make sure you're 6-12 inches from mic")
            
except sr.WaitTimeoutError:
    print("\n❌ TIMEOUT - No audio detected!")
    print("💡 Microphone might be muted or too quiet")
    print("💡 Check Windows sound settings")
except Exception as e:
    print(f"\n❌ Error: {e}")

print("\n" + "="*60)
print("ALTERNATIVE: Try Realtek Microphone")
print("="*60)

try:
    # Use device index 18 (Realtek HD Audio Mic)
    with sr.Microphone(device_index=18) as source:
        print("\n🔧 Calibrating...")
        recognizer.adjust_for_ambient_noise(source, duration=2)
        print(f"✅ Energy: {recognizer.energy_threshold}")
        
        print("\n🎤 SPEAK NOW!")
        audio = recognizer.listen(source, timeout=8, phrase_time_limit=5)
        print("✅ Audio captured!")
        
        print("🔄 Converting...")
        try:
            text = recognizer.recognize_google(audio)
            print(f"\n✅ SUCCESS with Realtek!")
            print(f"Heard: '{text}'")
        except sr.UnknownValueError:
            print("❌ Could not understand")
            
except sr.WaitTimeoutError:
    print("❌ TIMEOUT with Realtek")
except Exception as e:
    print(f"❌ Error: {e}")

print("\n" + "="*60)
print("DIAGNOSTIC COMPLETE")
print("="*60)
print("\n💡 TIPS:")
print("  1. Speak LOUDLY (almost shouting)")
print("  2. Speak CLEARLY (pronounce each word)")
print("  3. Be 6-12 inches from microphone")
print("  4. Minimize background noise")
print("  5. Check Windows mic volume is at 100%")
print("  6. Make sure mic isn't muted")
