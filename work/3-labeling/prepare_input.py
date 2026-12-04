"""Prepare model input for the Preclass labeling lab. Use --ids-only for sharing."""

import argparse
import csv
import io
import json
import random
import subprocess
import sys
from datetime import datetime, timedelta
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
EXCLUSIONS = "work/clean/excluded_accounts.csv"
BLIND_FIELDS = (
    "ma_tin",
    "kieu",
    "cau_hoc_vien_viet",
    "loi_ai_dang_duoc_tra_loi",
    "tin_truoc_cua_nguoi_hoc_trong_hoi_thoai",
)


def read_csv(path):
    with (ROOT / path).open(encoding="utf-8-sig", newline="") as source:
        return list(csv.DictReader(source))


def blind_input():
    sheet = sorted(read_csv("data/hand_label_sheet.csv"), key=lambda row: int(row["stt"]))
    if [int(row["stt"]) for row in sheet] != list(range(1, 31)):
        raise ValueError("Expected exactly 30 numbered positions on the hand-label sheet")
    return [{field: row[field] for field in BLIND_FIELDS} for row in sheet]


def sampled_input(count, seed, excluded_ref, pro_users=False):
    if excluded_ref:
        content = subprocess.check_output(
            ["git", "show", f"{excluded_ref}:{EXCLUSIONS}"], cwd=ROOT
        ).decode("utf-8-sig")
        exclusions = list(csv.DictReader(io.StringIO(content)))
    else:
        exclusions = read_csv(EXCLUSIONS)

    excluded = {row["ma_hv"] for row in exclusions}
    chat = [row for row in read_csv("data/05_tutor_chat.csv") if row["ma_hv"] not in excluded]
    if pro_users:
        selected = {row["ma_hv"] for row in read_csv("work/clean/pro_users.csv")}
        if len(selected) != 4 or selected & excluded:
            raise ValueError("Expected four eligible pro users")
        chat = [row for row in chat if row["ma_hv"] in selected]
    eligible_ids = sorted(row["ma_tin"] for row in chat)
    if len(eligible_ids) != len(set(eligible_ids)):
        raise ValueError("Expected one source row per ma_tin")
    sampled_ids = eligible_ids if pro_users else random.Random(seed).sample(eligible_ids, count)
    sampled_set = set(sampled_ids)

    previous_by_conversation = {}
    inputs_by_id = {}
    for row in sorted(chat, key=lambda item: (item["thoi_diem_vn"], item["ma_tin"])):
        timestamp = datetime.fromisoformat(row["thoi_diem_vn"])
        conversation = (row["ma_hv"], row["video"])
        previous = previous_by_conversation.get(conversation) if row["video"] else None
        if previous and not timedelta(0) < timestamp - previous[0] <= timedelta(minutes=45):
            previous = None

        if row["ma_tin"] in sampled_set:
            inputs_by_id[row["ma_tin"]] = {
                "ma_tin": row["ma_tin"],
                "kieu": row["kieu"],
                "cau_hoc_vien_viet": row["cau_hoc_vien_viet"],
                "loi_ai_dang_duoc_tra_loi": row["loi_ai_dang_duoc_tra_loi"],
                "tin_truoc_cua_nguoi_hoc_trong_hoi_thoai": previous[1] if previous else "",
                "phan_hoi_ai_luot_truoc": previous[2] if previous else "",
                "dang_lam_bai": row["dang_lam_bai"],
            }
            if pro_users:
                inputs_by_id[row["ma_tin"]]["ma_hv"] = row["ma_hv"]

        previous_by_conversation[conversation] = (
            timestamp, row["cau_hoc_vien_viet"], row["cau_ai_tra_loi"]
        )

    return [inputs_by_id[message_id] for message_id in sampled_ids]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("codebook", "sample", "blind", "holdout", "pro"))
    parser.add_argument("--excluded-ref", help="Read the common exclusion list from this Git ref")
    parser.add_argument("--seed", type=int, help="Override the reproducible sampling seed")
    parser.add_argument("--ids-only", action="store_true", help="Omit all chat content")
    args = parser.parse_args()

    if args.mode in ("blind", "holdout"):
        if args.seed is not None or args.excluded_ref is not None:
            parser.error("The blind fixture uses all 30 rows in sheet order without sampling")
        rows = blind_input()
        if args.mode == "holdout":
            rows = rows[15:]
    elif args.mode == "pro":
        rows = sampled_input(None, None, args.excluded_ref, pro_users=True)
    else:
        count, default_seed = (50, 20261203) if args.mode == "codebook" else (300, 20261204)
        seed = default_seed if args.seed is None else args.seed
        rows = sampled_input(count, seed, args.excluded_ref)

    if len({row["ma_tin"] for row in rows}) != len(rows):
        raise ValueError("Duplicate message ID in model input")
    if args.ids_only:
        rows = [row["ma_tin"] for row in rows]

    sys.stdout.reconfigure(encoding="utf-8")
    json.dump(rows, sys.stdout, ensure_ascii=False)
    print()


if __name__ == "__main__":
    main()
