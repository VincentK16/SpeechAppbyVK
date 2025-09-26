# Azure AI Speech App

A simple Streamlit application that converts text to speech using Azure AI Speech services.

## Features

- 🎤 Text-to-speech conversion using Azure AI Speech services
- 🎧 In-browser audio playback
- 💾 Audio file download capability
- 🎵 Multiple voice options (male/female, different accents)
- ⚙️ Easy configuration through sidebar
- 🔒 Secure credential handling

## Prerequisites

1. **Azure Speech Service**: You need an Azure subscription and a Speech service resource
   - Go to [Azure Portal](https://portal.azure.com/)
   - Create a Speech service resource
   - Note down the subscription key and region

2. **Python 3.8+**: Make sure you have Python installed

## Installation

1. Clone or download this repository
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

1. **Start the application**:
   ```bash
   streamlit run app.py
   ```

2. **Configure Azure credentials**:
   - Open the sidebar (click the arrow in the top-left)
   - Enter your Azure Speech Subscription Key
   - Enter your Azure Region (e.g., "eastus", "westus2")

3. **Generate speech**:
   - Enter the text you want to convert to speech
   - Select your preferred voice from the dropdown
   - Click "Speak" to generate the audio
   - Listen using the built-in audio player
   - Optionally download the audio file

## Available Voices

The app includes several voice options:
- **Aria** (Female, US English)
- **Davis** (Male, US English) 
- **Jenny** (Female, US English)
- **Guy** (Male, US English)
- **Emma** (Female, UK English)
- **Ryan** (Male, UK English)

## Configuration

The app requires the following Azure Speech service configuration:

- **Subscription Key**: Your Azure Speech service key
- **Region**: The Azure region where your Speech service is deployed
- **Voice**: Select from available neural voices

## Security Notes

- Subscription keys are handled securely (masked input field)
- Keys are not stored permanently in the application
- Always keep your Azure credentials confidential

## Troubleshooting

1. **"Speech synthesis canceled" error**: Check your subscription key and region
2. **Network errors**: Ensure you have internet connectivity
3. **Audio not playing**: Try refreshing the page or using a different browser

## Requirements

- streamlit>=1.28.0
- azure-cognitiveservices-speech>=1.32.0

## License

This project is for demonstration purposes. Make sure to comply with Azure's terms of service when using their Speech services.