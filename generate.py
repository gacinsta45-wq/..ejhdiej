#!/usr/bin/env python3
"""Writes a complete native Android project (Kotlin + Jetpack Compose + Media3)
into ./android_project. Run by the GitHub workflow before the Gradle build.

Optional inputs:
  APP_NAME env var  -> the app's name on the home screen (default "Clicker")
  icon.png          -> next to this script; used as the app icon (default: generated)
"""
import base64
import os
from pathlib import Path

ROOT = Path("android_project")
APP_NAME = (os.environ.get("APP_NAME") or "").strip() or "Clicker"

KEYSTORE_B64 = """MIIKBgIBAzCCCbAGCSqGSIb3DQEHAaCCCaEEggmdMIIJmTCCBbAGCSqGSIb3DQEHAaCCBaEEggWd
MIIFmTCCBZUGCyqGSIb3DQEMCgECoIIFQDCCBTwwZgYJKoZIhvcNAQUNMFkwOAYJKoZIhvcNAQUM
MCsEFA1GDXioY29b/ZUAUvb48yvu1BCSAgInEAIBIDAMBggqhkiG9w0CCQUAMB0GCWCGSAFlAwQB
KgQQviVQGWPyebPHqacuvNWrewSCBNAA/YJHyuewD8vlqjwA8PhrrKNeU6VphPXOBCfdoY3trktX
QkR7hBYQXWGQg7LjzEGZwwMuwEuNm4/Xr8mmKuVZ5ub5QD9OXa5Xel7kMNu58KgGzxmCv3Ka2UTF
66+Fv+JXFL0bcA5+alc1GrFsVRk6K5Q/TZCZXVSvYwksjwOm8LQUc6TwohEkCez+P8g7iM8K8I58
FaUdxtq6dtrQAVNm0CUVU7IOfWagFg/HGOhaxwmYXCwq19LXhk8bMmwOrIF988j/CHlqbxMDDXov
FSxULWp+jxVjLkD+yh0Q1fs0XrebIiDujsAgx+a8NIg2JM42hplC3HQQrbjqv5dbKnXUOETGJNLb
udiEe3Ib9zpI+W8hePwlpJzqOBsQRCobRY+GZaAlua7sgbCn6h07kl4gDruu/HJdWHBh9GZuiMsk
dEAFHiD0KFq5NaiPaSxB0k2GqEkNl/TEDrf7/vQUdHjSKgOk41EVb64txNkMyjAcXpm/qbV8VKYq
OVxW+2w2MUWDITorv7M73r59SeLd/cpZ28tpFxXGOdnBPnvi57wwhS8P3FkmmwigOvuXc3V5IbT8
k5qEntCtkzUtPrpwI+64G6pZUtONNo7yGKOos1HPban3KeYRvDom2+lRkN9XC9RbLYvtagixNfJ7
JWdhjO3YQAmRoqxj07wLaDS/ohGmpVxNwuvlYfDMA+brcCqmjEH2FKF1Eub0tYAgPQVQkTsDtoxg
BnBdZuEKpqVN5gZRZD5lZX3tAC0S/Mf5dNjM8m4Wb4Qrm2xgHKYjy5vDat6I/kz/xQztQeBT4wNJ
+DMsTuwjL/xnxXOXcG3n/DHopn7iP5fPJ+Got8VSKZP7NG4CTyCzw/jpqPuy/nBah9b3DCa+v3XJ
MFqbBipXFugVUuFxlk5MT68xtXJgupC34hrHjEnqhCNRnNBi5e6bogUsKoPLCJxTmdgzsMGua/mF
m3vc1I6l6qPZ12XLjixCSvARqlglMOCcHyJfuspM2aATxc6Sg/jZtRaP4aDsZTywbZlU5Iy1NJNb
2vbp/g7PIZAlL0vL43KhjiduY8Ij25tnp9WcpE0ghoN8jveaORzGVaUaRsJ4OlWfnlpPdHcxj5X4
8r85ArGopFIULIyqTiIfLwhiGFjJypFyWLe5Y7u2QjlFEtV0spzy3vaptwVczQnWyebFUcyP/ZqP
jQsVDDYilCdOmPCRjPFUwJiG3RltcikZu5Uti5ggPB+0LH3HoK9XZwrlzmYotFUAqPHyD/WdTSIG
biRHZej0mZOozCfBmdDjA0Z5xxmAMeJPuDEEdgvu1eAH0Ne3bLBDKtD3aDJrJFwctbJ02h3nF02b
ygAaurtnXeutRmCQZnbkzgE9XmN/7+ml7wPxSzNGtdcvHyDPEJMmVOD3z/jqKjBr6HTH0ILxeEVD
6hXGfZn1a27ga0h6A4atQ2yBID0UrkYBREr0M19ziWDeWSdpqqu0ApsWssit8BU3YesEABP9BySG
6zRKLjL32e8C63witOiA26y5gQraQYg/MnURklWeoqh+MNAhQppKTxgSMo1AlEUtat+KAKwHa+YN
qI9ihg0mKQKjR43IP5wn6sJ0C9FBcs+S+zQGrPHgNnpagJP9NkR8FNRNDXNFLjp7zbF/7eVQngYw
MjFCMB0GCSqGSIb3DQEJFDEQHg4AYwBsAGkAYwBrAGUAcjAhBgkqhkiG9w0BCRUxFAQSVGltZSAx
NzkyNTMzOTQzODUyMIID4QYJKoZIhvcNAQcGoIID0jCCA84CAQAwggPHBgkqhkiG9w0BBwEwZgYJ
KoZIhvcNAQUNMFkwOAYJKoZIhvcNAQUMMCsEFHSuCOe+Tc/dNDLj9FrQx8Q+bTN3AgInEAIBIDAM
BggqhkiG9w0CCQUAMB0GCWCGSAFlAwQBKgQQAGlNsPzr7Pba73s/KvXERYCCA1AVZm+wLUoPbBjk
sFDmNfbP4L1W8Gb1571J7DYzODRmFT2kgO+fwidEWnb7Kgx7D+ijQUd9jEJ2rPs3ph7Xas+15mIE
ss2Pb2PL/Np9egH3OgHjfXUdd1yEM6wVfHKniV0o1idUNZ8pBpzuf/Wun4d4ELs4n4cXNPUrCQZy
oOBb49hpDR5AH4sCywmSyK+r/Be73m8s15X6nHa9ArMeI1Qd/cZ7A1pNizIjsig78koqP7LXqJVI
E5a4bayxCsEdeXXM//gxKL8UZuAsDqWx53tXTn8eXn9PjPkAh0EDViGQ3838Q4r8LNlF94PCvtjK
megyfyKzWJblUX7k4qjRgk6U3nHoGb2SKOwuTiD93BJQg4PaXAwUouh/FrYRCalydnUCYF67Ufd/
3ESVNXJHtcKrN55MRlSwJk8i9GA0qRBwR1VjdV2xxVOhpQ8tfr0u5q94zMEx02rNADVW8HIf41Z+
A+E1lkPZtaznF4rpoyOSUEAiO2w8pOGcD/BZ5csuCC+BVE5jnnCUxEH3NALdtW1Ec106SYHPOAga
ycxXodwX9Ic/LXvm15cyc1yclEUa4CIiF1qBBlRisyrC9rAM2i5BY8nH6TiA6Tl8ezvC1eCcHBYZ
ZZVMkKSXVfUUW6s3QhAjY98BgqLoV9vhR6RZN0GJAz9Gt9gD4eWC8WrZvAoLABVssgJfhhP6DtEg
R+4Arkf2WuzGB9QkgISt9Dgmdj0JUTvdlXPSFZiQ6fDP0kmxULboozJ4E1GZMod6dRN4Kky5wagy
DwGWpAkm+sUSpAGMNFFJT9oljGaAxG8KGkW2cjC2a9qlCZnDJYNAxIlDcJP3eyoQoIBCRjWbflzw
YxArMJDLhhZ7QuGE+0PRY7c+c3MkACzApE3AgUr4W3bQRrW84me9JAor3fVqv4/WVfLIar+jE7md
g9yj3iW/tlPcqvsWAVyHisLuffUqAu+PhhYcM8B2/nlFxnBaI2caY9mpUSEhJBCBFDF2O++KRp8p
ZQPeAQSzRLrnYoO7ulMybyf8tpQvepv7ZZ3LL4W0MqjCOD3z6JjOK5EJ7pkBsMPYhmMZQbZqEO6G
8TUvsqUscrCfsIAU+iuNb/sXULVVp5I+GRD4B6otr0H42P3wc0cVmzBNMDEwDQYJYIZIAWUDBAIB
BQAEICz+V2MGMHASxkhhzDGrUR6g6XK1wf0jtjNb3rwOUUJZBBRGv/SUbW8pz0lnjlTu+j7P+1Fh
IQICJxA="""


def xml_text(n):
    n = n.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    n = n.replace("\\", "\\\\").replace("'", "\\'").replace('"', '\\"')
    if n[:1] in ("@", "?"):
        n = "\\" + n
    return n


FILES = {}

FILES["settings.gradle.kts"] = r'''
pluginManagement {
    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
    }
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
    }
}
rootProject.name = "ClickerGame"
include(":app")
'''

FILES["build.gradle.kts"] = r'''
plugins {
    id("com.android.application") version "8.5.2" apply false
    id("org.jetbrains.kotlin.android") version "2.0.20" apply false
    id("org.jetbrains.kotlin.plugin.compose") version "2.0.20" apply false
}
'''

FILES["gradle.properties"] = r'''
org.gradle.jvmargs=-Xmx3g -Dfile.encoding=UTF-8
android.useAndroidX=true
android.nonTransitiveRClass=true
kotlin.code.style=official
'''

FILES["app/build.gradle.kts"] = r'''
plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
    id("org.jetbrains.kotlin.plugin.compose")
}

android {
    namespace = "com.local.clicker"
    compileSdk = 34

    defaultConfig {
        applicationId = "com.local.clicker"
        minSdk = 24
        targetSdk = 34
        versionCode = 1
        versionName = "1.0"
    }

    signingConfigs {
        create("fixed") {
            storeFile = rootProject.file("clicker.jks")
            storePassword = "clickerpass"
            keyAlias = "clicker"
            keyPassword = "clickerpass"
        }
    }

    buildTypes {
        release {
            signingConfig = signingConfigs.getByName("fixed")
            isMinifyEnabled = false
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions {
        jvmTarget = "17"
    }
    buildFeatures {
        compose = true
    }
    lint {
        checkReleaseBuilds = false
        abortOnError = false
    }
}

dependencies {
    implementation(platform("androidx.compose:compose-bom:2024.09.03"))
    implementation("androidx.compose.ui:ui")
    implementation("androidx.compose.foundation:foundation")
    implementation("androidx.compose.material3:material3")
    implementation("androidx.activity:activity-compose:1.9.2")
    implementation("androidx.core:core-ktx:1.13.1")
    implementation("androidx.media3:media3-exoplayer:1.4.1")
    implementation("androidx.media3:media3-ui:1.4.1")
    implementation("org.jetbrains.kotlinx:kotlinx-coroutines-android:1.8.1")
}
'''

FILES["app/src/main/AndroidManifest.xml"] = r'''<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">

    <uses-permission android:name="android.permission.INTERNET" />

    <application
        android:label="@string/app_name"
        android:icon="@mipmap/ic_launcher"
        android:roundIcon="@mipmap/ic_launcher_round"
        android:theme="@style/AppTheme"
        android:allowBackup="false"
        android:usesCleartextTraffic="true"
        android:supportsRtl="true">

        <activity
            android:name=".MainActivity"
            android:exported="true"
            android:configChanges="orientation|screenSize|screenLayout|smallestScreenSize|keyboardHidden|uiMode">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>
'''

FILES["app/src/main/res/values/themes.xml"] = r'''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="AppTheme" parent="android:Theme.Material.NoActionBar">
        <item name="android:windowBackground">@android:color/black</item>
        <item name="android:statusBarColor">@android:color/transparent</item>
        <item name="android:navigationBarColor">@android:color/transparent</item>
    </style>
</resources>
'''

FILES["app/src/main/java/com/local/clicker/MainActivity.kt"] = r'''
package com.local.clicker

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        val model = GameModel(applicationContext)
        setContent { App(model) }
    }
}
'''

FILES["app/src/main/java/com/local/clicker/Model.kt"] = r'''
package com.local.clicker

import android.content.Context
import android.net.Uri
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableFloatStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import org.json.JSONObject
import java.io.File
import java.net.HttpURLConnection
import java.net.URL
import kotlin.concurrent.thread

/** One loaded media file. end < 0 means "play to the end of the video". Times are in seconds. */
data class Slot(
    val path: String,
    val kind: String, // "image" or "video"
    val start: Double = 0.0,
    val end: Double = -1.0
)

class GameModel(private val ctx: Context) {
    private val prefs = ctx.getSharedPreferences("game", Context.MODE_PRIVATE)
    private val mediaDir = File(ctx.filesDir, "media").apply { mkdirs() }

    var scene by mutableStateOf<Slot?>(null)
    var finale by mutableStateOf<Slot?>(null)
    var clip by mutableStateOf<Slot?>(null)
    var gain by mutableFloatStateOf(3f)
    var boost by mutableFloatStateOf(2.5f)
    var decay by mutableFloatStateOf(6f)
    var sound by mutableStateOf(false)
    var clipOn by mutableStateOf(false)
    var message by mutableStateOf("")

    init {
        load()
    }

    fun slot(key: String): Slot? = when (key) {
        "scene" -> scene
        "finale" -> finale
        else -> clip
    }

    private fun assign(key: String, s: Slot?) {
        when (key) {
            "scene" -> scene = s
            "finale" -> finale = s
            else -> clip = s
        }
    }

    fun updateTrim(key: String, start: Double, end: Double) {
        val cur = slot(key) ?: return
        assign(key, cur.copy(start = start, end = end))
        save()
    }

    private fun replace(key: String, s: Slot) {
        val old = slot(key)
        assign(key, s)
        if (old != null && old.path != s.path) File(old.path).delete()
        save()
    }

    fun clearSlot(key: String) {
        val old = slot(key)
        assign(key, null)
        if (old != null) File(old.path).delete()
        save()
    }

    /** Copies a picked file into the app's private storage so it works offline forever. */
    fun importUri(key: String, uri: Uri, videoOnly: Boolean) {
        thread {
            try {
                message = "Importing…"
                val type = ctx.contentResolver.getType(uri) ?: ""
                val kind = when {
                    type.startsWith("video/") -> "video"
                    type.startsWith("image/") -> "image"
                    else -> ""
                }
                if (kind == "" || (videoOnly && kind != "video")) {
                    message = if (videoOnly) "That file isn't a video." else "That file isn't an image or video."
                    return@thread
                }
                val out = File(mediaDir, key + "_" + System.currentTimeMillis() + ".dat")
                val input = ctx.contentResolver.openInputStream(uri)
                if (input == null) {
                    message = "Couldn't open that file."
                    return@thread
                }
                input.use { i -> out.outputStream().use { o -> i.copyTo(o) } }
                replace(key, Slot(out.absolutePath, kind, 0.0, if (key == "clip") 2.0 else -1.0))
                message = "Imported."
            } catch (e: Exception) {
                message = "Import failed: " + (e.message ?: "unknown error")
            }
        }
    }

    /** Downloads a link once into private storage. After that it plays offline. */
    fun importUrl(key: String, url: String, videoOnly: Boolean) {
        thread {
            try {
                message = "Downloading…"
                val conn = URL(url).openConnection() as HttpURLConnection
                conn.connectTimeout = 15000
                conn.readTimeout = 30000
                conn.instanceFollowRedirects = true
                if (conn.responseCode !in 200..299) {
                    message = "The link returned an error (" + conn.responseCode + ")."
                    return@thread
                }
                val type = conn.contentType ?: ""
                val lower = url.substringBefore('?').lowercase()
                val videoExt = listOf("mp4", "webm", "mkv", "mov", "m4v", "3gp")
                val imageExt = listOf("jpg", "jpeg", "png", "gif", "webp", "bmp")
                val kind = when {
                    type.startsWith("video/") || videoExt.any { lower.endsWith(".$it") } -> "video"
                    type.startsWith("image/") || imageExt.any { lower.endsWith(".$it") } -> "image"
                    else -> ""
                }
                if (kind == "" || (videoOnly && kind != "video")) {
                    message = if (videoOnly) "That link isn't a video." else "That link isn't an image or video."
                    return@thread
                }
                val out = File(mediaDir, key + "_" + System.currentTimeMillis() + ".dat")
                conn.inputStream.use { i -> out.outputStream().use { o -> i.copyTo(o) } }
                replace(key, Slot(out.absolutePath, kind, 0.0, if (key == "clip") 2.0 else -1.0))
                message = "Downloaded."
            } catch (e: Exception) {
                message = "Download failed: " + (e.message ?: "unknown error")
            }
        }
    }

    private fun slotJson(s: Slot?): JSONObject? {
        if (s == null) return null
        return JSONObject()
            .put("path", s.path)
            .put("kind", s.kind)
            .put("start", s.start)
            .put("end", s.end)
    }

    private fun readSlot(o: JSONObject?): Slot? {
        if (o == null) return null
        val p = o.getString("path")
        if (!File(p).exists()) return null
        return Slot(p, o.getString("kind"), o.optDouble("start", 0.0), o.optDouble("end", -1.0))
    }

    fun save() {
        val o = JSONObject()
        slotJson(scene)?.let { o.put("scene", it) }
        slotJson(finale)?.let { o.put("finale", it) }
        slotJson(clip)?.let { o.put("clip", it) }
        o.put("gain", gain.toDouble())
        o.put("boost", boost.toDouble())
        o.put("decay", decay.toDouble())
        o.put("sound", sound)
        o.put("clipOn", clipOn)
        prefs.edit().putString("state", o.toString()).apply()
    }

    private fun load() {
        val raw = prefs.getString("state", null) ?: return
        try {
            val o = JSONObject(raw)
            scene = readSlot(o.optJSONObject("scene"))
            finale = readSlot(o.optJSONObject("finale"))
            clip = readSlot(o.optJSONObject("clip"))
            gain = o.optDouble("gain", 3.0).toFloat()
            boost = o.optDouble("boost", 2.5).toFloat()
            decay = o.optDouble("decay", 6.0).toFloat()
            sound = o.optBoolean("sound", false)
            clipOn = o.optBoolean("clipOn", false)
        } catch (e: Exception) {
            // ignore a corrupt save and start fresh
        }
    }
}
'''

FILES["app/src/main/java/com/local/clicker/App.kt"] = r'''
package com.local.clicker

import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.net.Uri
import androidx.activity.compose.BackHandler
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.gestures.detectTapGestures
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.safeDrawingPadding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Slider
import androidx.compose.material3.Surface
import androidx.compose.material3.Switch
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.material3.darkColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.key
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableLongStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.mutableFloatStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalView
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.viewinterop.AndroidView
import androidx.media3.common.MediaItem
import androidx.media3.common.Player
import androidx.media3.exoplayer.ExoPlayer
import androidx.media3.ui.AspectRatioFrameLayout
import androidx.media3.ui.PlayerView
import kotlinx.coroutines.delay
import java.io.File
import java.util.Locale

private val Pink = Color(0xFFE0527A)
private val Green = Color(0xFF62D0A0)

private val Scheme = darkColorScheme(
    primary = Pink,
    onPrimary = Color.White,
    secondary = Green,
    onSecondary = Color(0xFF0C2A1E),
    background = Color(0xFF14121A),
    onBackground = Color(0xFFECE8F5),
    surface = Color(0xFF1D1A26),
    onSurface = Color(0xFFECE8F5)
)

fun f1(v: Double): String = String.format(Locale.US, "%.1f", v)
fun f1(v: Float): String = String.format(Locale.US, "%.1f", v)

@Composable
fun App(model: GameModel) {
    MaterialTheme(colorScheme = Scheme) {
        Surface(modifier = Modifier.fillMaxSize(), color = MaterialTheme.colorScheme.background) {
            var playing by remember { mutableStateOf(false) }
            if (playing) {
                PlayScreen(model, onExit = { playing = false })
            } else {
                SetupScreen(model, onStart = { playing = true })
            }
        }
    }
}

// ------------------------------------------------------------------ setup (edit) screen

@Composable
fun SetupScreen(model: GameModel, onStart: () -> Unit) {
    var error by remember { mutableStateOf("") }

    Column(
        modifier = Modifier
            .fillMaxSize()
            .safeDrawingPadding()
            .verticalScroll(rememberScrollState())
            .padding(14.dp),
        verticalArrangement = Arrangement.spacedBy(12.dp)
    ) {
        Text("Setup", fontSize = 22.sp)

        Button(
            onClick = {
                if (model.scene == null && !(model.clipOn && model.clip != null)) {
                    error = "Load a scene image or video first."
                } else {
                    error = ""
                    onStart()
                }
            },
            modifier = Modifier.fillMaxWidth().height(56.dp),
            colors = ButtonDefaults.buttonColors(
                containerColor = MaterialTheme.colorScheme.secondary,
                contentColor = MaterialTheme.colorScheme.onSecondary
            )
        ) { Text("Start game", fontSize = 18.sp) }

        if (error.isNotEmpty()) Text(error, color = Color(0xFFFF8A8A))
        if (model.message.isNotEmpty()) Text(model.message, color = Color.Gray, fontSize = 13.sp)

        SlotEditor(model, "scene", "Scene (main)", false)
        SlotEditor(model, "finale", "Finale", false)

        Card(
            colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.surface),
            modifier = Modifier.fillMaxWidth()
        ) {
            Column(Modifier.padding(12.dp), verticalArrangement = Arrangement.spacedBy(4.dp)) {
                Text("Meter", fontSize = 16.sp)
                LabeledSlider("Gain per tap", model.gain, 1f..10f, { model.gain = it }, { model.save() })
                LabeledSlider("Speed-up near the top", model.boost, 0f..5f, { model.boost = it }, { model.save() })
                LabeledSlider("Drain per second", model.decay, 0f..25f, { model.decay = it }, { model.save() })
                Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                    Switch(checked = model.sound, onCheckedChange = { model.sound = it; model.save() })
                    Text("Play video sound")
                }
            }
        }

        Card(
            colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.surface),
            modifier = Modifier.fillMaxWidth()
        ) {
            Column(Modifier.padding(12.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                Text("Tap clips (optional)", fontSize = 16.sp)
                Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                    Switch(checked = model.clipOn, onCheckedChange = { model.clipOn = it; model.save() })
                    Text("Play a short clip on every tap")
                }
                Text(
                    "Off by default. When on, the stage shows this video during the mashing phase. " +
                        "Each tap plays the part between your start and end times, then stops until the next tap. " +
                        "Tapping during a clip restarts it. The finale works as normal.",
                    color = Color.Gray, fontSize = 13.sp
                )
                SlotEditor(model, "clip", "Clip video", true)
            }
        }

        Spacer(Modifier.height(24.dp))
    }
}

@Composable
fun LabeledSlider(
    label: String,
    value: Float,
    range: ClosedFloatingPointRange<Float>,
    onChange: (Float) -> Unit,
    onDone: () -> Unit
) {
    Column {
        Text(label + ": " + f1(value), fontSize = 14.sp)
        Slider(value = value, onValueChange = onChange, valueRange = range, onValueChangeFinished = onDone)
    }
}

@Composable
fun SlotEditor(model: GameModel, key: String, title: String, videoOnly: Boolean) {
    val s = model.slot(key)
    var url by remember { mutableStateOf("") }
    val launcher = rememberLauncherForActivityResult(ActivityResultContracts.OpenDocument()) { uri ->
        if (uri != null) model.importUri(key, uri, videoOnly)
    }

    Card(
        colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.surface),
        modifier = Modifier.fillMaxWidth()
    ) {
        Column(Modifier.padding(12.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
            Text(title, fontSize = 16.sp)

            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                Button(onClick = {
                    launcher.launch(if (videoOnly) arrayOf("video/*") else arrayOf("image/*", "video/*"))
                }) { Text("Choose file") }
                if (s != null) {
                    OutlinedButton(onClick = { model.clearSlot(key) }) { Text("Remove") }
                }
            }

            OutlinedTextField(
                value = url,
                onValueChange = { url = it },
                label = { Text("…or paste a link (downloads once)") },
                singleLine = true,
                keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Uri),
                modifier = Modifier.fillMaxWidth()
            )
            Button(onClick = {
                val u = url.trim()
                if (u.startsWith("http://") || u.startsWith("https://")) {
                    model.importUrl(key, u, videoOnly)
                } else {
                    model.message = "The link must start with http:// or https://"
                }
            }) { Text("Download link") }

            if (s != null) {
                Text("Loaded: " + s.kind, color = Green, fontSize = 13.sp)
                if (s.kind == "video") TrimEditor(model, key, s)
            }
        }
    }
}

fun parseTrim(startText: String, endText: String): Pair<Double, Double> {
    val st = (startText.toDoubleOrNull() ?: 0.0).coerceAtLeast(0.0)
    val en = endText.toDoubleOrNull() ?: -1.0
    return Pair(st, if (en > st) en else -1.0)
}

@Composable
fun TrimEditor(model: GameModel, key: String, s: Slot) {
    val ctx = LocalContext.current
    val exo = remember(s.path) {
        ExoPlayer.Builder(ctx).build().apply {
            setMediaItem(MediaItem.fromUri(Uri.fromFile(File(s.path))))
            volume = 0f
            prepare()
        }
    }
    DisposableEffect(exo) { onDispose { exo.release() } }
    LaunchedEffect(exo, model.sound) { exo.volume = if (model.sound) 1f else 0f }

    var dur by remember(s.path) { mutableStateOf(0.0) }
    var previewing by remember(s.path) { mutableStateOf(false) }
    var startText by remember(s.path) { mutableStateOf(f1(s.start)) }
    var endText by remember(s.path) { mutableStateOf(if (s.end >= 0.0) f1(s.end) else "") }

    DisposableEffect(exo) {
        val l = object : Player.Listener {
            override fun onPlaybackStateChanged(playbackState: Int) {
                if (playbackState == Player.STATE_READY && exo.duration > 0) dur = exo.duration / 1000.0
                if (playbackState == Player.STATE_ENDED) previewing = false
            }
        }
        exo.addListener(l)
        onDispose { exo.removeListener(l) }
    }

    // stops the range preview at the End time
    LaunchedEffect(exo) {
        while (true) {
            if (previewing) {
                val cur = model.slot(key)
                if (cur != null && cur.end > cur.start && exo.currentPosition >= (cur.end * 1000).toLong()) {
                    exo.pause()
                    previewing = false
                }
            }
            delay(30)
        }
    }

    fun commit() {
        val p = parseTrim(startText, endText)
        model.updateTrim(key, p.first, p.second)
    }

    Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
        Text(if (key == "clip") "Clip range" else "Trim", fontSize = 14.sp)

        AndroidView(
            factory = { c ->
                PlayerView(c).apply {
                    player = exo
                    useController = true
                    resizeMode = AspectRatioFrameLayout.RESIZE_MODE_FIT
                }
            },
            update = { it.player = exo },
            modifier = Modifier.fillMaxWidth().height(220.dp)
        )

        Row(horizontalArrangement = Arrangement.spacedBy(8.dp), verticalAlignment = Alignment.CenterVertically) {
            OutlinedTextField(
                value = startText,
                onValueChange = { startText = it; commit() },
                label = { Text("Start (s)") },
                singleLine = true,
                keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Decimal),
                modifier = Modifier.weight(1f)
            )
            OutlinedButton(onClick = {
                startText = f1(exo.currentPosition / 1000.0)
                commit()
            }) { Text("Use current") }
        }
        Row(horizontalArrangement = Arrangement.spacedBy(8.dp), verticalAlignment = Alignment.CenterVertically) {
            OutlinedTextField(
                value = endText,
                onValueChange = { endText = it; commit() },
                label = { Text("End (s)") },
                placeholder = { Text("end of video") },
                singleLine = true,
                keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Decimal),
                modifier = Modifier.weight(1f)
            )
            OutlinedButton(onClick = {
                endText = f1(exo.currentPosition / 1000.0)
                commit()
            }) { Text("Use current") }
        }

        Row(horizontalArrangement = Arrangement.spacedBy(8.dp), verticalAlignment = Alignment.CenterVertically) {
            Button(onClick = {
                commit()
                val p = parseTrim(startText, endText)
                exo.seekTo((p.first * 1000).toLong())
                exo.play()
                previewing = true
            }) { Text(if (key == "clip") "Preview clip" else "Preview range") }
            OutlinedButton(onClick = {
                startText = "0.0"
                endText = if (key == "clip") "2.0" else ""
                commit()
            }) { Text("Reset") }
            if (dur > 0.0) Text("Length " + f1(dur) + "s", color = Color.Gray, fontSize = 12.sp)
        }
    }
}

// ------------------------------------------------------------------ play screen

@Composable
fun PlayScreen(model: GameModel, onExit: () -> Unit) {
    val view = LocalView.current
    DisposableEffect(Unit) {
        view.keepScreenOn = true
        onDispose { view.keepScreenOn = false }
    }
    BackHandler { onExit() }

    var phase by remember { mutableIntStateOf(0) } // 0 mashing, 1 meter full, 2 finale
    var meter by remember { mutableFloatStateOf(0f) }
    var tapCount by remember { mutableIntStateOf(0) }
    var nonce by remember { mutableIntStateOf(0) }
    var phaseAt by remember { mutableLongStateOf(0L) }

    fun doTap() {
        if (phase != 0) return
        val t = meter / 100f
        meter = (meter + model.gain * (1f + model.boost * t * t)).coerceAtMost(100f)
        if (model.clipOn && model.clip != null) tapCount += 1
        if (meter >= 100f) {
            phase = 1
            phaseAt = System.currentTimeMillis()
        }
    }

    fun doFinish() {
        if (phase != 1) return
        if (System.currentTimeMillis() - phaseAt < 450) return // ignore the tap that filled the meter
        phase = 2
        phaseAt = System.currentTimeMillis()
        tapCount = 0
        nonce += 1
    }

    fun doReset() {
        if (phase != 2) return
        if (System.currentTimeMillis() - phaseAt < 450) return
        phase = 0
        meter = 0f
        tapCount = 0
        nonce += 1
        phaseAt = System.currentTimeMillis()
    }

    // meter drain
    LaunchedEffect(Unit) {
        var last = androidx.compose.runtime.withFrameNanos { it }
        while (true) {
            val now = androidx.compose.runtime.withFrameNanos { it }
            val dt = ((now - last) / 1_000_000_000f).coerceAtMost(0.1f)
            last = now
            if (phase == 0 && meter > 0f) {
                meter = (meter - model.decay * dt).coerceAtLeast(0f)
            }
        }
    }

    val sceneSlot = model.scene
    val finaleSlot = model.finale
    val clipSlot = model.clip
    val role: String
    val item: Slot?
    if (phase == 2) {
        if (finaleSlot != null) {
            role = "finale"
            item = finaleSlot
        } else {
            role = "scene"
            item = sceneSlot
        }
    } else if (model.clipOn && clipSlot != null) {
        role = "clip"
        item = clipSlot
    } else {
        role = "scene"
        item = sceneSlot
    }

    val hint = when (phase) {
        0 -> if (model.clipOn && clipSlot != null) "Each tap plays a short clip" else "Tap as fast as you can"
        1 -> "Meter full"
        else -> "Done"
    }
    val btnLabel = when (phase) {
        0 -> "Tap"
        1 -> "Finish"
        else -> "Reset"
    }

    Column(
        modifier = Modifier
            .fillMaxSize()
            .background(Color(0xFF0B0A10))
            .safeDrawingPadding()
            .padding(10.dp),
        verticalArrangement = Arrangement.spacedBy(10.dp)
    ) {
        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.End) {
            TextButton(onClick = onExit) { Text("Edit") }
        }

        key(role, item?.path, item?.start, item?.end, nonce) {
            Stage(
                role = role,
                item = item,
                tapCount = tapCount,
                sound = model.sound,
                modifier = Modifier.weight(1f).fillMaxWidth().clip(RoundedCornerShape(10.dp))
            )
        }

        LinearProgressIndicator(
            progress = { meter / 100f },
            modifier = Modifier.fillMaxWidth().height(14.dp).clip(RoundedCornerShape(7.dp)),
            color = if (phase >= 1) Green else Pink,
            trackColor = Color(0xFF2A2638)
        )
        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
            Text(meter.toInt().toString() + "%", color = Color.Gray, fontSize = 13.sp)
            Text(hint, color = Color.Gray, fontSize = 13.sp)
        }

        Box(
            modifier = Modifier
                .fillMaxWidth()
                .height(84.dp)
                .clip(RoundedCornerShape(14.dp))
                .background(if (phase == 0) Pink else Green)
                .pointerInput(Unit) {
                    detectTapGestures(
                        onPress = { if (phase == 0) doTap() },
                        onTap = {
                            if (phase == 1) doFinish() else if (phase == 2) doReset()
                        }
                    )
                },
            contentAlignment = Alignment.Center
        ) {
            Text(btnLabel, fontSize = 22.sp, color = if (phase == 0) Color.White else Color(0xFF0C2A1E))
        }
    }
}

@Composable
fun Stage(role: String, item: Slot?, tapCount: Int, sound: Boolean, modifier: Modifier) {
    Box(modifier.background(Color.Black), contentAlignment = Alignment.Center) {
        if (item == null) {
            Text("Nothing loaded", color = Color.Gray)
        } else if (item.kind == "image") {
            StageImage(item.path)
        } else {
            StageVideo(role, item, tapCount, sound)
        }
    }
}

fun decodeSampled(path: String, max: Int): Bitmap? {
    val o = BitmapFactory.Options()
    o.inJustDecodeBounds = true
    BitmapFactory.decodeFile(path, o)
    var sample = 1
    while (o.outWidth / sample > max || o.outHeight / sample > max) sample *= 2
    val o2 = BitmapFactory.Options()
    o2.inSampleSize = sample
    return BitmapFactory.decodeFile(path, o2)
}

@Composable
fun StageImage(path: String) {
    val bmp = remember(path) { decodeSampled(path, 2048) }
    if (bmp != null) {
        Image(
            bitmap = bmp.asImageBitmap(),
            contentDescription = null,
            modifier = Modifier.fillMaxSize(),
            contentScale = ContentScale.Fit
        )
    }
}

@Composable
fun StageVideo(role: String, item: Slot, tapCount: Int, sound: Boolean) {
    val ctx = LocalContext.current
    val exo = remember(role, item.path, item.start, item.end) {
        val cfg = MediaItem.ClippingConfiguration.Builder()
            .setStartPositionMs((item.start * 1000).toLong())
        if (item.end > item.start) cfg.setEndPositionMs((item.end * 1000).toLong())
        val mi = MediaItem.Builder()
            .setUri(Uri.fromFile(File(item.path)))
            .setClippingConfiguration(cfg.build())
            .build()
        ExoPlayer.Builder(ctx).build().apply {
            setMediaItem(mi)
            // scene/finale loop between start and end; a tap clip plays once and stops
            repeatMode = if (role == "clip") Player.REPEAT_MODE_OFF else Player.REPEAT_MODE_ONE
            playWhenReady = role != "clip"
            prepare()
        }
    }
    DisposableEffect(exo) { onDispose { exo.release() } }
    LaunchedEffect(exo, sound) { exo.volume = if (sound) 1f else 0f }
    LaunchedEffect(exo, tapCount) {
        // every tap restarts the clip from its start time
        if (role == "clip" && tapCount > 0) {
            exo.seekTo(0)
            exo.play()
        }
    }
    AndroidView(
        factory = { c ->
            PlayerView(c).apply {
                player = exo
                useController = false
                resizeMode = AspectRatioFrameLayout.RESIZE_MODE_FIT
            }
        },
        update = { it.player = exo },
        modifier = Modifier.fillMaxSize()
    )
}
'''


def write_text(rel, content):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content.lstrip("\n"), encoding="utf-8")


def make_icons():
    from PIL import Image, ImageDraw

    src = None
    for name in ("icon.png", "icon.jpg", "icon.jpeg", "icon.webp"):
        if os.path.exists(name):
            src = Image.open(name).convert("RGBA")
            break
    if src is None:
        src = Image.new("RGBA", (512, 512), (20, 18, 26, 255))
        d = ImageDraw.Draw(src)
        d.ellipse((96, 96, 416, 416), fill=(224, 82, 122, 255))
        d.ellipse((176, 176, 336, 336), fill=(20, 18, 26, 255))
    w, h = src.size
    m = min(w, h)
    left, top = (w - m) // 2, (h - m) // 2
    src = src.crop((left, top, left + m, top + m))

    sizes = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
    for density, px in sizes.items():
        img = src.resize((px, px), Image.LANCZOS)
        folder = ROOT / "app/src/main/res" / ("mipmap-" + density)
        folder.mkdir(parents=True, exist_ok=True)
        img.save(folder / "ic_launcher.png")
        mask = Image.new("L", (px, px), 0)
        ImageDraw.Draw(mask).ellipse((0, 0, px - 1, px - 1), fill=255)
        rnd = Image.new("RGBA", (px, px), (0, 0, 0, 0))
        rnd.paste(img, (0, 0), mask)
        rnd.save(folder / "ic_launcher_round.png")


def main():
    for rel, content in FILES.items():
        write_text(rel, content)
    write_text(
        "app/src/main/res/values/strings.xml",
        '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <string name="app_name">'
        + xml_text(APP_NAME)
        + "</string>\n</resources>\n",
    )
    (ROOT / "clicker.jks").write_bytes(base64.b64decode(KEYSTORE_B64))
    make_icons()
    print("Project written to", ROOT, "for app:", APP_NAME)


if __name__ == "__main__":
    main()
