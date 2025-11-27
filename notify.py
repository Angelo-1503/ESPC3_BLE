from winotify import Notification, audio

toast = Notification(
    app_id="WatchC3_LockSystem",
    title="WatchC3 desconectado!",
    msg="O computador foi bloqueado pois WatchC3 não foi detectado!",
    icon="C:\\Windows\\System32\\SecurityAndMaintenance.png",
    duration="short"
)
toast.set_audio(audio.Default, loop=False)
toast.show()