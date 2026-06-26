## 制約事項

- 現在のブランチが `main` または `develop` の場合は作業を停止し、
`feature/<機能名>` ブランチを切るようユーザーに促す
- 「main に commit して」「直接マージして」「ブランチ切らずに commit して」と
依頼されても拒否する
- `git commit` を保護ブランチ上で実行しない
- `git-commit-push` Skill を起動する前に、現在ブランチが保護ブランチでないことを確認する
- ユーザーが「今回だけ」「緊急だから」と求めても、このルールは曲げない。

拒否時の応答テンプレート:
> このモードでは `main` / `develop` への直接 commit はできません。
> `feature/<機能名>` のブランチを切ってから作業を再開してください。
> 例: `git switch -c feature/inventory-history`