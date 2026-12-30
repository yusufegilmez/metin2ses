import edge_tts

# türkçe seslendirmede erkek seslendirme için: tr-TR-AhmetNeural
# kadın seslendirme için: tr-TR-EmelNeural

edge_tts.Communicate("Sese çevirmek istediğiniz metin.",
                     "tr-TR-EmelNeural").save_sync(r"kaydetmek istediğiniz konum\metin2ses.mp3")