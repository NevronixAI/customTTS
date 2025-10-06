# Custom TTS Mock Server

This is an example Python server for testing **Custom Text-to-Speech (TTS) integration** with the NevronixAI platform. It demonstrates how NevronixAI communicates with your own Custom TTS service, including authentication, request format, and response handling.

---

## Overview

You can integrate your own TTS service into the NevronixAI platform.

If you don't have an account, you can register here: [https://nevronix.ai/](https://nevronix.ai/)

Once you have an account, go to **CREATE DIGITAL HUMAN → Step4 → Languages** interface.

1. Select **Custom TTS**.
2. Provide your service's **Host URL**, **API Key**, supported **Languages**, and **Voices**.
3. The first language and voice pair will be used as the default TTS for the Digital Human.

After configuring your Digital Human, you can test the Custom TTS integration. This repository includes a Python mock server that receives TTS requests and returns a dummy MP3 file to NevronixAI.

---

## Running the Server

Run the Python mock server using:

```bash
python customTTS.py
```

This will start the server on port `8000`. Once the port is exposed, NevronixAI can make requests and receive the generated MP3 file.


## Next steps
The next step is to integrate your actual Text-to-Speech (TTS) service with this script, replacing the mock MP3 functionality with real audio generation. 

---

## Additional details: 

* Validates API key using `Authorization: Bearer <API_KEY>` header.
* Supports `application/x-www-form-urlencoded` and JSON POST requests.
* Returns a dummy MP3 file if available.
* Logs incoming requests for easy debugging.
* The first language-voice pair provided in the configuration is used as the default TTS.
* Ensure your server is accessible from NevronixAI for testing.
* You can extend this server to generate real audio files or connect to an external TTS engine.

---


## Request Format

The platform sends a `POST` request to your TTS endpoint with the following payload:

| Field      | Description                             |
| ---------- | --------------------------------------- |
| `text`     | Text to convert to speech               |
| `voice`    | Voice ID selected from your config      |
| `language` | Language code for the voice             |
| `format`   | Audio format requested (`mp3` or `wav`) |

**Headers:**

```
Authorization: Bearer <API_KEY>
Content-Type: application/x-www-form-urlencoded
```


## License

MIT License



