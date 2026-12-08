# Phản tư (reflection) Day 22

| Câu hỏi | Trả lời |
|---|---|
| 1 · Zero-std | Với p̂ = 0,95 và G = 8: 0,95⁸ + 0,05⁸ ≈ 0,66342. Khi mọi reward bằng nhau, advantage và gradient đóng góp từ nhóm đều bằng 0 nếu beta = 0. Theo `results/own/manifest.json`, trung bình 5 bước cuối: GRPO 0,75, DAPO 0,9667; khác công thức do p thay đổi theo bài và model, reward có nhiều thành phần và dynamic sampling. |
| 2 · Format và tính đúng | Trên `results/own/heldout.jsonl`, gồm cả greedy: P(đúng ∣ đạt C1) của base là 538/996 = 54,02%, GRPO 953/987 = 96,55%, DAPO 976/1000 = 97,60%. Format của base đã đạt 99,6% (`results/metrics.json`), nên cải thiện chủ yếu đến từ tính đúng hơn. |
| 3 · pass@1 và pass@4 | pass@1 đo xác suất đúng của một mẫu, pass@4 đo xác suất có ít nhất một mẫu đúng trong bốn mẫu; phân phối câu trả lời có thể làm đổi thứ hạng. Trên held-out, DAPO hơn GRPO ở pass@1 (97,25% so với 94,375%), nhưng GRPO hơn DAPO ở pass@4 (99,5% so với 99%). Entropy chỉ là dấu hiệu độ phân tán, không tự chứng minh đáp án đa dạng hữu ích (`results/metrics.json`, `results/own/manifest.json`). |
| 4 · CI và cỡ mẫu | CI 95% DAPO − GRPO là [0,01125; 0,0475], không chứa 0 (`results/metrics.json`). Với 200 bài độc lập và tỷ lệ p≈0,5, sai số chuẩn một tỷ lệ khoảng √(0,25/200)=0,0354; sai số chênh lệch cặp còn phụ thuộc phương sai hiệu từng cặp. Với một tỷ lệ và giả định độc lập, cỡ mẫu cho nửa độ rộng CI 95% là 0,03 xấp xỉ 1,96²×0,25/0,03² ≈ 1.068 bài; so sánh cặp cần ước lượng phương sai hiệu và cơ cấu họ bài. |
| 5 · Nhiều thành phần thay đổi | Chỉ có thể nói về tác động của cả cấu hình, không quy hiệu quả cho từng yếu tố. Tiếp theo giữ seed, dữ liệu và điều kiện đánh giá cố định, thay một thành phần tại một thời điểm và so trên dev. |
| 6 · Verifier yếu | Theo dõi FPR và score inflation giữa verifier yếu và C1, kèm ví dụ completion. Reward train có thể tăng do khai thác verifier chứ không phải tính đúng hơn. |
| 7 · RLVR, SFT, DPO | RLVR phù hợp khi có kết quả kiểm chứng tự động như số học; SFT phù hợp khi có ví dụ đầu vào–đầu ra chuẩn; DPO phù hợp khi có cặp câu trả lời được con người hoặc nguồn đáng tin cậy xếp hạng. |
| Khai báo AI · Công cụ, phần việc đã dùng, cách kiểm lại hoặc ghi không dùng | Cần hoàn thiện trước khi nộp. |
