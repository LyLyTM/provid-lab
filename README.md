# provid-lab

Kiểm chứng số học chính xác (phân số `Fraction`, thư viện chuẩn thuần) các
con số trong abstract [arXiv:2612.44258](https://arxiv.org/abs/2612.44258)
— *Beyond Simplified Scenarios: Diagnosing Commonsense Violations in
Production-Oriented Video Generation* (Shubo Lin và 8 đồng tác giả; nộp
28/12/2026). Chỉ đọc abstract; không tái lập thí nghiệm gốc. Mô hình đồ
chơi ghi rõ là đồ chơi.

## Abstract công bố gì

- **ProVIDBench**: **180 video** từ **3 model** text-to-video hàng đầu, prompt
  phức tạp có cấu trúc shot, **4 domain** sản xuất, **hơn 600 issue** được
  người gán nhãn kèm khoảng thời gian.
- **ProVIDScope**: framework agentic kiểm chứng issue ứng viên bằng câu hỏi
  trung lập trên clip cục bộ, tinh chỉnh lặp các kết quả chưa kết luận; vượt
  model đóng nguồn ở thiết lập đánh giá trực tiếp, đạt **78,5% hiệu năng
  người**.
- **ProVID-Train**: **hơn 3k video** sinh ra được **chính ProVIDScope gán
  nhãn**, dùng hậu huấn luyện critic gọn; Global-Local Policy Optimization
  ghép reward cấp trajectory với credit assignment theo issue.
- **ProVIDCritic-9B** cải thiện hơn baseline **25,95%** trên ProVIDBench và
  **6,8%** trên Spotlight, lần lượt ở overall F1 và M-score.

Abstract không nêu: F1/M-score tuyệt đối của baseline hay critic, hiệu năng
người tuyệt đối, điểm model đóng nguồn bị vượt, phân phối video theo
model×domain, số issue chính xác, hay khoảng tin cậy nào.

## Phát hiện kiểm chứng (Fraction chính xác)

1. **Lưới 3×4 = 12 ô, cân bằng hoàn hảo chỉ là đồ chơi.** Nếu chia đều: 15
   video/ô, 60/model, 45/domain — nhưng abstract không nói chia đều, nên một
   ô có thể mỏng hơn nhiều và kết luận theo domain/model không suy được.
   Hơn 600 issue nghĩa là **>10/3 ≈ 3,33 issue/video** và trung bình
   **>50 issue/ô** — cả hai là cận dưới nghiêm ngặt ("over"), không phải số
   đếm.
2. **78,5% của người là tỉ lệ không có tử số.** Khoảng cách còn lại đúng
   43/200 = 21,5% hiệu năng người, nhưng hiệu năng người tuyệt đối (F1?)
   không nêu, nên điểm tuyệt đối của ProVIDScope không suy được; "vượt model
   đóng nguồn" cũng không kèm điểm của phía bị vượt — biên thắng có thể là
   0,1 hay 20 điểm.
3. **Dữ liệu train tự gán nhãn bởi chính hệ đạt 78,5% người.** Hơn 3k video
   train gấp **>50/3 ≈ 16,7 lần** benchmark 180 video, nhưng nhãn do
   ProVIDScope sinh — critic học từ giáo viên còn cách người 21,5%, nên lỗi
   hệ thống của giáo viên được chưng cất vào học trò; abstract không nêu
   kiểm tra tay nào trên nhãn train.
4. **+25,95% và +6,8% mơ hồ tương đối hay điểm phần trăm.** Nếu tương đối:
   F1 baseline tối đa 2000/2519 ≈ 79,40% (để critic ≤ 100%); nếu điểm phần
   trăm: baseline tối đa 74,05%. Hai cách đọc cho trần baseline chênh hơn 5
   điểm, và không cách nào cho điểm tuyệt đối. Tỉ lệ hai mức tăng đúng
   519/136 ≈ 3,82 lần — nhưng F1 và M-score là hai metric trên hai benchmark
   khác nhau, tỉ lệ này không so được độ khó.
5. **Độ chính xác in không đều.** 25,95% (2 chữ số thập phân, khoảng làm
   tròn rộng 0,01 điểm) đặt cạnh 6,8% và 78,5% (1 chữ số, khoảng rộng 0,1
   điểm — gấp 10 lần) và hai cận dưới "over 600"/"over 3k" không số chính
   xác: abstract trộn ba mức độ chính xác khác nhau, con số trông chính xác
   nhất (25,95) lại là con số thiếu nền nhất.

## Chạy

```bash
python3 -m unittest discover -s tests -v
python3 benchmarks/bench.py
```

## English summary

Exact-arithmetic (`Fraction`, stdlib only) audit of the ProVIDBench
abstract (arXiv:2612.44258): 180 videos × 3 T2V models × 4 domains = 12
cells (15/cell only if balanced, unstated), >10/3 issues per video, 78.5%
of human performance with no absolute human score, >3k self-labelled
training videos (>50/3× the benchmark) from a teacher 21.5% below human,
and +25.95%/+6.8% critic gains ambiguous between relative and points
(baseline caps 79.40% vs 74.05% under the two readings).
