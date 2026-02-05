package com.example.speechtotextapp

import android.Manifest
import android.content.Intent
import android.content.pm.PackageManager
import android.os.Bundle
import android.speech.RecognitionListener
import android.speech.RecognizerIntent
import android.speech.SpeechRecognizer
import android.widget.Button
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import androidx.core.app.ActivityCompat
import androidx.core.content.ContextCompat
import java.util.Locale

class MainActivity : AppCompatActivity() {
private fun processForISL(spokenText: String): List<String> {
    
    val tokens = spokenText.lowercase().split(" ")
    
    val stopWords = setOf("is", "am", "are", "the", "a", "an", "to", "of", "in")

    val parsedTokens = tokens.filter { word ->
        !stopWords.contains(word)
    }

    // (Optional) Here you would add logic to reorder words if needed
    
    return parsedTokens
}

    private var speechRecognizer: SpeechRecognizer? = null
    private lateinit var txtResult: TextView   // ✅ moved to class level

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)      // ✅ REQUIRED
        setContentView(R.layout.activity_main)

        val btnSpeak = findViewById<Button>(R.id.btnSpeak)
        txtResult = findViewById(R.id.txtResult)

        // 🎤 Ask mic permission
        if (ContextCompat.checkSelfPermission(
                this,
                Manifest.permission.RECORD_AUDIO
            ) != PackageManager.PERMISSION_GRANTED
        ) {
            ActivityCompat.requestPermissions(
                this,
                arrayOf(Manifest.permission.RECORD_AUDIO),
                1
            )
        }

        btnSpeak.setOnClickListener {
            startListening()
        }
    }

    private fun startListening() {
        speechRecognizer?.destroy()
        speechRecognizer = SpeechRecognizer.createSpeechRecognizer(this)

        speechRecognizer?.setRecognitionListener(object : RecognitionListener {

            override fun onReadyForSpeech(params: Bundle?) {
                txtResult.text = "Listening..."
            }

            override fun onResults(results: Bundle) {
    val matches = results.getStringArrayList(SpeechRecognizer.RESULTS_RECOGNITION)
    val spokenText = matches?.get(0) ?: "No speech detected"
    
    // Display raw text
    txtResult.text = spokenText
    
    // ✅ NEW: Process the text for ISL
    if (matches != null) {
        val islTokens = processForISL(spokenText)
        
        // For now, let's just print the result to Logcat or a specific TextView to verify
        println("ISL Keywords: $islTokens") 
        // Example Output: If you said "I am going to school", this list is now ["i", "going", "school"]
        
        // NEXT STEP: You will pass 'islTokens' to your video player function
    }
}

            override fun onError(error: Int) {
                txtResult.text = "Error. Tap Speak again."
            }

            override fun onBeginningOfSpeech() {}
            override fun onRmsChanged(rmsdB: Float) {}
            override fun onBufferReceived(buffer: ByteArray?) {}
            override fun onEndOfSpeech() {}
            override fun onPartialResults(partialResults: Bundle?) {}
            override fun onEvent(eventType: Int, params: Bundle?) {}
        })

        val intent = Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH).apply {
            putExtra(
                RecognizerIntent.EXTRA_LANGUAGE_MODEL,
                RecognizerIntent.LANGUAGE_MODEL_FREE_FORM
            )
            putExtra(RecognizerIntent.EXTRA_LANGUAGE, Locale.getDefault())
        }

        speechRecognizer?.startListening(intent)
    }

    override fun onDestroy() {
        super.onDestroy()
        speechRecognizer?.destroy()
    }
}