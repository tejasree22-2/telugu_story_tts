# Telugu Text-to-Speech Project

A Python project that converts Telugu text stories into natural-sounding speech using the Sarvam AI Text-to-Speech API with the bulbul:v3 model.

## Project Description

This project demonstrates converting Telugu stories to MP3 audio files using Sarvam AI's advanced TTS model. It includes two classic Telugu moral stories that can be converted to speech.

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- Sarvam AI API key (get one at https://api.sarvam.ai)

### Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/telugu_story_tts.git
   cd telugu_story_tts
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment:
   - On Linux/Mac: `source venv/bin/activate`
   - On Windows: `venv\Scripts\activate`

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Create a `.env` file and add your Sarvam API key:
   ```bash
   echo "SARVAM_API_KEY=your_api_key_here" > .env
   ```

## Python Setup

### Running the TTS Script

Generate the audio files by running:

```bash
python tts.py
```

This will read the story files (`story1.txt`, `story2.txt`) and generate MP3 files (`story1.mp3`, `story2.mp3`) in the `audio/` directory.

## Telugu Stories

### Story 1: లక్ష్మి - Lakshmi (Trust)

ఒక గ్రామంలో లక్ష్మి అనే బాలుడు ఉండేవాడు. ఒక రోజు బజారుకు వెళ్ళాడు. బజారులో ఒక డబ్బు బెల్ట్‌ను గుర్తు లేకుండా పడబాసాడు. ఆ డబ్బులతో బజారులో బాగా ఆటలు ఆడాడు. కానీ ఇంటికి వెళ్ళాడు. ఇల్లు చలిగా ఉంది. డబ్బు ఇచ్చి బెల్‌త్, బట్టలు కొనుక్కోబాట్టం లేదు.

రాత్రి నిద్ర పట్టలేదు. "ఈ డబ్బు నాది కాదు, ఎవరిదై ఉంటుందో?" ఆలోచన. ఉదయాన్నే బజారుకు వెళ్ళాడు. ఆ డబ్బు ఒక పేద వాణ్ణి యజమాని డబ్బు. ఆయనకు ఇచ్చాడు. ఆ ఆశ్రాముడు చాలా హుషారయ్యాడు. "బాగు బాగు, నువ్వు చాలా నమ్మకమైన వాడివి"అని చెప్పాడు.

లక్ష్మి ముఖం నవ్వు నవ్వు. ఇంటిలో హాయిగా నిద్ర పట్టాడు. 

**నైతే ఏమిటి?** - నమ్మకం ఉన్న వాడు ఎప్పటికీ శాంతిగా ఉంటాడు.

---

### Story 2: గిరిజా - Girija (Kindness)

ఒక గ్రామంలో గిరిజా అనే బాలిక ఉండేది. ఆమెకు ఇల్లు దగ్గర ఒక చిట్టెలమ్మ ఉండేది. ఒకరోజు ఆమె బాటలో వెళ్ళుతుండగా, ఒక ఎద్దు బలహీనంగా ఉందని చూశాడు. ఆ ఎద్దు బాగా ఆకలితో ఉండేది. గిరిజాకు హాయి పుచ్చుకుంది. ఇంటి నుండి గజ్జెలు, ఆహారంతెచ్చి ఆ ఎద్దుకు ఇచ్చాడు.

ఆ ఎద్దు యజమాని బాగా ఆశ్చర్యపోయాడు. "బాగు, బాగు, బాలు, నువ్వు ఎద్దుకు బాగా చేశావు"అని చెప్పాడు.

కొన్నాళ్ళకు, గిరిజాకు ఒక బంగారు బాటను, బహుమతిగా ఇచ్చాడు. 

ఆ గ్రామస్తులు ఆశ్చర్యపోయారు. "ఇది ఎలా జరిగింద?"అని అడిగారు. 

"ఎద్దు యజమాని బాగు, గిరిజాకు ఇష్టం. ఆశ ఉన్న హృదయం, బాగు ఫలం ఇస్తుంది"అని గ్రామాధిపతి చెప్పాడు.

**నైతే ఏమిటి?** - ఇతరులకు బాగా చేస్తే, దేవుడు మనకు బాగా ఇస్తాడు.

---

## Audio Samples

### Story 1: లక్ష్మి (Lakshmi)

<audio controls>
  <source src="audio/story1.mp3" type="audio/mpeg">
  Your browser does not support the audio element.
</audio>

### Story 2: గిరిజా (Girija)

<audio controls>
  <source src="audio/story2.mp3" type="audio/mpeg">
  Your browser does not support the audio element.
</audio>

## License

MIT License
