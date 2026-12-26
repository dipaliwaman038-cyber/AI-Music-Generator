
import numpy as np
import tensorflow as tf
import pretty_midi

# Load trained model
model = tf.keras.models.load_model(
    "models/music_generator.keras"
)

# Generate starting note
current_note = np.array([[60 / 127, 80 / 127]], dtype=np.float32)

# Create MIDI file
midi = pretty_midi.PrettyMIDI()
instrument = pretty_midi.Instrument(program=0)

start_time = 0.0
duration = 0.4

# Generate 100 notes
for i in range(100):

    prediction = model.predict(current_note, verbose=0)

    pitch = int(np.clip(round(prediction[0][0] * 127), 0, 127))
    velocity = int(np.clip(round(prediction[0][1] * 127), 1, 127))

    note = pretty_midi.Note(
        velocity=velocity,
        pitch=pitch,
        start=start_time,
        end=start_time + duration
    )

    instrument.notes.append(note)

    current_note = prediction.astype(np.float32)
    start_time += duration

midi.instruments.append(instrument)

# Save generated music
midi.write("output/generated_music.mid")

print("Music generated successfully!")
print("Saved: output/generated_music.mid")
