// Live clock
function updateLiveTime() {
    const now = new Date();
    document.getElementById("liveTime").innerText =
        now.toLocaleTimeString();
}
setInterval(updateLiveTime, 1000);
updateLiveTime();

// Alarm
function setAlarm() {
    const hour = document.getElementById("hour").value;
    const minute = document.getElementById("minute").value;

    fetch("/set_alarm", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ hour, minute })
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("status").innerText = data.status;
    });
}
