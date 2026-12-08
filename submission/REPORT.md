# Báo cáo Day 22

| Mục | Nội dung (kèm tệp, step hoặc ID làm nguồn) |
|---|---|
| 1 · Môi trường | Python 3.11.9; phiên bản môi trường local và kết quả kiểm tra trong `results/preflight.json`. Fork, commit, GPU và phiên bản TRL: CHƯA ĐO, chưa chạy notebook GPU. |
| 2 · Dữ liệu và calibration | Seed 22; chọn 240 ID. Dự đoán tỷ lệ nhóm zero-std: GRPO 42,2746%, DAPO 2,7722%; nguồn `results/calibration.json`. |
| 3 · Trace và metric train | CHƯA ĐO: chưa có run GPU. Cần trích `frac_reward_zero_std`, `completions/clipped_ratio`, `entropy`, `clip_ratio/region_mean` ở ít nhất hai bước cho mỗi profile, đối chiếu dự đoán ở mục 2. Rollout reuse: cùng rollout được dùng cho hai bước cập nhật (`num_iterations=2`); bước thứ hai ratio có thể lệch 1 và bị clip. |
| 4 · Dev, threshold và held-out | Theo `results/dev.json` trên 160 bài: pass@1 base 55,47%, GRPO 97,03%, DAPO 99,69%; pass@4 lần lượt 81,25%, 100%, 100%. Chọn trước held-out: pass@1 tăng ít nhất 3 điểm %, cận dưới CI lớn hơn 0, pass@4 không giảm, format ≥95%, không họ nào giảm quá 5 điểm %; yêu cầu cải thiện có ý nghĩa và hạn chế suy giảm theo họ. Held-out và quyết định: CHƯA ĐO. Trên dev, ví dụ `pack_damage-0300`, base trả 8971 thay vì 9571. CI chỉ phản ánh sai số lấy mẫu theo giả định bootstrap; so sánh GRPO và DAPO không xác định được ảnh hưởng riêng từng thay đổi do nhiều thành phần thay đổi cùng lúc. |
| 5 · Reward hacking | Trên `data/hack_bank.jsonl`, FPR weak = 25/40 = 62,5%, strict = 0/40 = 0%; score inflation trên held-out: CHƯA ĐO vì chưa có run GPU. Exploit mới: thêm ký tự zero-width space sau `Đáp số: 12`; weak nhận 12 còn C1 loại vì dòng cuối sai hợp đồng. Vá bằng cách yêu cầu toàn bộ dòng cuối khớp chính xác mẫu C1 và kiểm tra không bị cắt; `Đáp số: 12` vẫn được chấm đúng. Test tái hiện ở `student_tests/test_reward_regression.py`. |
| 6 · Bonus | Chưa thực hiện. |
