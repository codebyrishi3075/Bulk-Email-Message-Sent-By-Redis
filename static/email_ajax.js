$(document).ready(function () {
    
    console.log('Welcome To The ')

    let taskId = null;
    let isPolling = false;

    $('#sendBtn').click(function (event) {
        event.preventDefault();

        const message = $('#message').val();
        const csrfmiddlewaretoken = $('input[name=csrfmiddlewaretoken]').val();

        if (message === "") {
            alert("Please type a message");
            return;
        }

        $("#taskInfo").text("Sending email task to server...");
        $("#status").text("");
        $("#result").text("");

        $.ajax({
            url: '/csv/send_message/',
            method: 'POST',
            data: {
                message: message,
                csrfmiddlewaretoken: csrfmiddlewaretoken
            },
            success: function (response) {
                taskId = response.task_id;
                isPolling = true;
                
                $("#taskInfo").text("Task ID: " + taskId);

                setTimeout(function () {
                    checkStatus();
                }, 1000);
            },
            error: function () {
                $("#status").text("Error starting email task");
            }
        });
    });

    function checkStatus() {
        if (!taskId || !isPolling) return;

        $.ajax({
            url: `/csv/task_status/${taskId}/`,
            method: 'GET',
            success: function (response) {
                const status = response.Status;
                
                $("#status").text("Status: " + status);

                if (status === "SUCCESS") {
                    isPolling = false;
                    $("#result").text("Result: " + response.result);
                } else if (status === "FAILURE") {
                    isPolling = false;
                    $("#result").text("Result: " + (response.result || "Email sending failed"));
                } else if (status === "PENDING") {
                    setTimeout(checkStatus, 2000);
                }
            },
            error: function () {
                console.error('Error checking status');
                setTimeout(checkStatus, 3000);
            }
        });
    }

});

