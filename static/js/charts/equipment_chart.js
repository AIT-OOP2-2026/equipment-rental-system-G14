
document.addEventListener('DOMContentLoaded', function () {

    // Pythonから渡された在庫データを取得
    const stockData = window.equipmentStockData;

    // グラフを表示する場所を取得
    const canvas = document.getElementById('equipmentStockChart');

    // データまたは表示領域が存在しない場合は終了
    if (!stockData || !canvas) {
        console.error('備品在庫グラフのデータを取得できません。');
        return;
    }

    // 棒グラフを作成
    new Chart(canvas, {
        type: 'bar',

        data: {
            labels: stockData.labels,
            datasets: [{
                label: '残り在庫数',
                data: stockData.values,
                backgroundColor: 'rgba(54, 162, 235, 0.6)',
                borderColor: 'rgba(54, 162, 235, 1)',
                borderWidth: 1
            }]
        },

        options: {
            responsive: true,

            scales: {
                y: {
                    beginAtZero: true,
                    min: 0,
                    ticks: {
                        stepSize: 1
                    },
                    title: {
                        display: true,
                        text: '在庫数（個）'
                    }
                },

                x: {
                    title: {
                        display: true,
                        text: '備品名'
                    }
                }
            },

            plugins: {
                legend: {
                    display: true
                },
                title: {
                    display: false
                }
            }
        }
    });

});
