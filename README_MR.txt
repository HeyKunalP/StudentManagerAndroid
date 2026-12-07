STUDENT MANAGER – ANDROID WEBVIEW PROJECT
=========================================

तुझ्या अपलोड केलेल्या Flask प्रोजेक्टवर आधारित Android WebView app source तयार केला आहे.
मूळ वेबसाइटचे Add / View / Edit / Delete routes ठेवले आहेत.

महत्त्वाचे: हा Android source project आहे; APK अजून compile झालेली नाही.
या build वातावरणात Android SDK उपलब्ध नसल्यामुळे इथे APK थेट तयार करता आली नाही.

1) APK चालण्यासाठी वेबसाइट URL आवश्यक
------------------------------------
Android app मधील MainActivity.kt मध्ये websiteUrl आहे. त्यात deploy केलेल्या Flask
वेबसाइटचा HTTPS URL द्यावा लागेल. सध्या placeholder URL आहे.

फक्त laptop वर localhost वापरून इतर फोनवर app चालणार नाही.

2) Flask backend hosting
------------------------
flask_backend folder मध्ये requirements.txt, Procfile आणि render.yaml दिले आहेत.
हा folder स्वतंत्र GitHub repository मध्ये upload करून Render वर deploy करता येईल.
Deploy झाल्यावर मिळालेला HTTPS URL नोंदव.

टीप: सध्याच्या app मध्ये login/authentication नाही. विद्यार्थ्यांची खरी वैयक्तिक माहिती
सार्वजनिक hosting वर टाकण्यापूर्वी login, access control, HTTPS आणि database backup
लावणे आवश्यक आहे. Render free service वर स्थानिक SQLite file कायमस्वरूपी टिकेलच असे नाही;
म्हणून production वापरासाठी persistent database/storage configure कर.

3) Android app मध्ये URL सेट कर
------------------------------
app/src/main/java/com/example/studentmanager/MainActivity.kt उघड.
private val websiteUrl = "https://REPLACE-WITH-YOUR-FLASK-URL"
या ओळीत तुझा खरा HTTPS URL टाक.

4) APK cloud मध्ये build करणे (Android Studio नसेल तरी)
------------------------------------------------------
1. StudentManagerAndroid हा पूर्ण folder GitHub repository मध्ये upload कर.
2. GitHub repository मध्ये Actions tab उघड.
3. Build Student Manager APK workflow निवडून Run workflow कर.
4. Build पूर्ण झाल्यावर workflow run मधील Artifacts विभागातून
   StudentManager-debug-apk download कर. ZIP उघडल्यावर app-debug.apk मिळेल.

5) Android Studio मधून स्थानिक build
------------------------------------
1. Android Studio > Open > StudentManagerAndroid folder निवड.
2. Gradle sync पूर्ण होऊ दे; Android SDK Platform 35 install कर.
3. Build > Build Bundle(s) / APK(s) > Build APK(s).
4. APK path: app/build/outputs/apk/debug/app-debug.apk

फोनमध्ये install करण्यापूर्वी APK स्वतःच्या project मधून build झाल्याची खात्री कर.
