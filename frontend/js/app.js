// app.js
document.addEventListener('DOMContentLoaded', () => {
    const targetBtns = document.querySelectorAll('.target-btn');
    const convertBtn = document.getElementById('convertBtn');
    const inputText = document.getElementById('inputText');
    const outputText = document.getElementById('outputText');
    const loader = document.getElementById('loader');
    const copyBtn = document.getElementById('copyBtn');

    let activeTarget = null;

    // 수신 대상 선택 이벤트
    targetBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            targetBtns.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            activeTarget = btn.dataset.target;
        });
    });

    // 변환하기 버튼 클릭 이벤트
    convertBtn.addEventListener('click', async () => {
        const text = inputText.value.trim();

        if (!activeTarget) {
            alert('받는 사람을 선택해주세요.');
            return;
        }

        if (!text) {
            alert('내용을 입력해주세요.');
            return;
        }

        setLoading(true);

        try {
            // FastAPI 서버의 /api/convert 엔드포인트 호출
            // /로 마운트된 static 파일에서 호출하므로 상대 경로 사용 가능
            const response = await fetch('/api/convert', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    text: text,
                    target_audience: activeTarget
                }),
            });

            if (!response.ok) {
                const errorData = await response.json();
                throw new Error(errorData.detail || '변환 실패');
            }

            const data = await response.json();
            outputText.value = data.converted_text;
        } catch (error) {
            console.error('Error:', error);
            alert(`오류 발생: ${error.message}`);
        } finally {
            setLoading(false);
        }
    });

    // 복사하기 버튼 클릭 이벤트
    copyBtn.addEventListener('click', () => {
        const text = outputText.value;
        if (!text) return;

        navigator.clipboard.writeText(text).then(() => {
            alert('클립보드에 복사되었습니다.');
        }).catch(err => {
            console.error('복사 실패:', err);
        });
    });

    function setLoading(isLoading) {
        if (isLoading) {
            loader.classList.remove('hidden');
            convertBtn.disabled = true;
            convertBtn.innerText = '변환 중...';
        } else {
            loader.classList.add('hidden');
            convertBtn.disabled = false;
            convertBtn.innerText = '변환하기';
        }
    }
});
