# Phản tư (reflection) Day 22

| Câu hỏi | Trả lời |
|---|---|
| 1 · Zero-std | Với p̂ = 0,95 và G = 8: 0,95⁸ + 0,05⁸ ≈ 0,66342. Khi mọi reward bằng nhau, advantage và gradient đóng góp từ nhóm đều bằng 0 nếu beta = 0. Đối chiếu log GPU: CHƯA ĐO. |
| 2 · Format và tính đúng | CHƯA ĐO vì chưa có completion GPU. Tính P(đúng ∣ đạt C1) = số completion đúng và đạt C1 / số completion đạt C1, rồi so giữa các checkpoint để tách cải thiện định dạng và tính toán. |
| 3 · pass@1 và pass@4 | pass@1 đo xác suất đúng của một mẫu, pass@4 đánh giá khả năng có ít nhất một mẫu đúng trong bốn mẫu; model có phân phối đa dạng hơn có thể đổi thứ hạng. Entropy chỉ là dấu hiệu độ phân tán, không tự chứng minh đáp án đa dạng hữu ích. Bảng thực nghiệm: CHƯA ĐO. |
| 4 · CI và cỡ mẫu | CI DAPO − GRPO: CHƯA ĐO. Với 200 bài độc lập và tỷ lệ p≈0,5, sai số chuẩn một tỷ lệ khoảng √(0,25/200)=0,0354; sai số chênh lệch cặp còn phụ thuộc phương sai hiệu từng cặp. Với một tỷ lệ và giả định độc lập, cỡ mẫu cho nửa độ rộng CI 95% là 0,03 xấp xỉ 1,96²×0,25/0,03² ≈ 1.068 bài; so sánh cặp cần ước lượng phương sai hiệu và cơ cấu họ bài. |
| 5 · Nhiều thành phần thay đổi | Chỉ có thể nói về tác động của cả cấu hình, không quy hiệu quả cho từng yếu tố. Tiếp theo giữ seed, dữ liệu và điều kiện đánh giá cố định, thay một thành phần tại một thời điểm và so trên dev. |
| 6 · Verifier yếu | Theo dõi FPR và score inflation giữa verifier yếu và C1, kèm ví dụ completion. Reward train có thể tăng do khai thác verifier chứ không phải tính đúng hơn. |
| 7 · RLVR, SFT, DPO | RLVR phù hợp khi có kết quả kiểm chứng tự động như số học; SFT phù hợp khi có ví dụ đầu vào–đầu ra chuẩn; DPO phù hợp khi có cặp câu trả lời được con người hoặc nguồn đáng tin cậy xếp hạng. |
| Khai báo AI · Công cụ, phần việc đã dùng, cách kiểm lại hoặc ghi không dùng | Cần hoàn thiện trước khi nộp. |
