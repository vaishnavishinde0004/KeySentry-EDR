function showSection(id){

    document.querySelectorAll('.section')
    .forEach(section=>{

        section.classList.remove('active');

    });

    document.getElementById(id)
    .classList.add('active');
}

/* INTELLIGENCE PANELS */

function showIntel(type){

    const intel =
    document.getElementById(
    'intelDetails'
    );

    if(type === "behavior"){

        intel.innerHTML = `

        <h5>
        Behavioral Analysis Engine
        </h5>

        <p>
        Monitors keyboard hooks,
        suspicious append behavior,
        abnormal keystroke bursts,
        and malicious listener activity.
        </p>
        `;
    }

    else if(type === "telemetry"){

        intel.innerHTML = `

        <h5>
        Endpoint Telemetry
        </h5>

        <p>
        Collecting real-time CPU,
        memory, process, and
        behavioral telemetry
        from monitored endpoints.
        </p>
        `;
    }

    else if(type === "process"){

        intel.innerHTML = `

        <h5>
        Process Enumeration
        </h5>

        <p>
        Enumerating active
        processes continuously
        using psutil-based
        monitoring engine.
        </p>
        `;
    }

    else if(type === "risk"){

        intel.innerHTML = `

        <h5>
        Threat Scoring Engine
        </h5>

        <p>
        Dynamic scoring based on:
        CPU usage,
        memory usage,
        keystroke growth,
        and behavioral heuristics.
        </p>
        `;
    }
}

/* CHARTS */

const timelineCtx =
document.getElementById('timelineChart');

const timelineChart =
new Chart(timelineCtx,{

    type:'line',

    data:{

        labels:[],

        datasets:[{

            label:'Risk Score',

            data:[],

            borderColor:'#00c8ff',

            backgroundColor:
            'rgba(0,200,255,0.1)',

            fill:true,

            tension:0.4
        }]
    }
});

const distributionCtx =
document.getElementById(
'distributionChart'
);

const distributionChart =
new Chart(distributionCtx,{

    type:'doughnut',

    data:{

        labels:[
            'LOW',
            'MEDIUM',
            'HIGH',
            'CRITICAL'
        ],

        datasets:[{

            data:[0,0,0,0],

            backgroundColor:[
                '#00ff99',
                '#ffcc00',
                '#ff8800',
                '#ff4444'
            ]
        }]
    }
});

/* FETCH LIVE DATA */

async function fetchDashboard(){

    const response =
    await fetch('/api/dashboard');

    const data =
    await response.json();

    /* METRICS */

    document.getElementById(
    'threatCount').innerText =
    data.threat_count;

    document.getElementById(
    'highestRisk').innerText =
    data.highest_risk;

    document.getElementById(
    'cpuUsage').innerText =
    data.cpu + "%";

    document.getElementById(
    'memoryUsage').innerText =
    data.memory + "%";

    /* FEED */

    const feed =
    document.getElementById(
    'threatFeed');

    feed.innerHTML = "";

    data.threats.forEach(threat=>{

        feed.innerHTML += `

        <div class="feed-item">

            <strong>
                ${threat.process}
            </strong>

            <div>
                PID:
                ${threat.pid}
            </div>

            <div>
                Severity:
                ${threat.severity}
            </div>

            <div>
                Risk:
                ${threat.risk_score}
            </div>

        </div>
        `;
    });

    /* PROCESS TABLE */

    const processTable =
    document.getElementById(
    'processTable');

    processTable.innerHTML = "";

    data.processes.forEach(proc=>{

        processTable.innerHTML += `

        <tr>

            <td>${proc.pid}</td>

            <td>${proc.name}</td>

            <td>${proc.cpu}%</td>

            <td>${proc.memory}%</td>

        </tr>
        `;
    });

    /* BEHAVIOR ENGINE */

    const behavior =
    document.getElementById(
    'behaviorContainer');

    behavior.innerHTML = "";

    data.threats.forEach(threat=>{

        behavior.innerHTML += `

        <div class="feed-item">

            Process:
            ${threat.process}

            <br>

            Behavioral Risk:
            ${threat.risk_score}

            <br>

            Severity:
            ${threat.severity}

        </div>
        `;
    });

    /* INCIDENT LOGS */

    const logs =
    document.getElementById(
    'incidentLogs');

    logs.innerHTML = "";

    data.logs.forEach(log=>{

        logs.innerHTML += log + "<br>";
    });

    logs.scrollTop =
    logs.scrollHeight;

    /* TIMELINE */

    timelineChart.data.labels.push(
        data.time
    );

    timelineChart.data.datasets[0]
    .data.push(
        data.highest_risk
    );

    if(
        timelineChart.data.labels.length
        > 15
    ){

        timelineChart.data.labels.shift();

        timelineChart.data.datasets[0]
        .data.shift();
    }

    timelineChart.update();

    /* DISTRIBUTION */

    distributionChart.data.datasets[0]
    .data = [

        data.severity_distribution.LOW,

        data.severity_distribution.MEDIUM,

        data.severity_distribution.HIGH,

        data.severity_distribution.CRITICAL
    ];

    distributionChart.update();
}

setInterval(fetchDashboard,2000);

fetchDashboard();