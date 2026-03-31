# ELI10 Bot 👦

Aplikasi CLI sederhana yang menjelaskan topik kompleks menjadi penjelasan mudah dipahami anak berusia 10 tahun, menggunakan LangChain dan OpenAI.

## Contoh
```
Enter topic: blockchain
```

Output: penjelasan blockchain dengan bahasa sederhana, analogi kehidupan sehari-hari, maksimal 3 paragraf.

---

## Apa itu LangChain?

LangChain adalah framework Python yang membantu developer membangun aplikasi berbasis LLM dengan lebih mudah. LangChain menyediakan komponen siap pakai seperti PromptTemplate dan Chain, sehingga kita tidak perlu membangun semuanya dari nol.

## Kenapa Tidak Langsung Pakai API OpenAI Saja?

Secara teknis bisa, tapi LangChain membuat kode lebih rapi dan terstruktur:

- **Lebih rapi** -- prompt, chain, dan logic dipisah per file
- **Bisa dipakai ulang** -- PromptTemplate bisa digunakan di banyak tempat
- **Mudah diganti** -- kalau mau ganti dari OpenAI ke model lain, tidak perlu ubah banyak kode
- **Mudah dikembangkan** -- chain bisa disambung dengan chain lain untuk kebutuhan yang lebih kompleks

## Konsep Dasar

### LLM (Large Language Model)
Model AI yang dilatih dengan sangat banyak data teks sehingga bisa memahami dan menghasilkan teks. Contohnya GPT-4 dari OpenAI. Di project ini, LLM bertugas untuk menjelaskan seperti guru kepada anak 10 tahun.

### Prompt
Instruksi yang dikirim ke LLM untuk mengarahkan jawaban yang dihasilkan. Semakin jelas instruksinya, semakin bagus hasilnya. Di project ini, prompt menginstruksikan LLM untuk menjelaskan topik seperti guru kepada anak 10 tahun.

### Chain
Rangkaian komponen yang disambung menjadi satu alur kerja. Di project ini alurnya adalah: `User Input -> PromptTemplate -> LLM -> Output`. Langchain menggunakan tanda `|` untuk menyambung tiap komponen, mirip seperti pipa air yang mengalirkan data dari satu tahap ke tahap berikutnya.

---

## Struktur project
```
eli10-bot/
    main.py                 <- titik masuk program CLI
    chains/
        explain_chain.py    <- pipeline LangChain
    prompts/
        explain_prompt.py   <- template prompt
    README.md
    requirements.txt
    .env                    <- API key (tidak di-commit)
```

## Dependencies

| Library | Fungsi |
|---------|--------|
| `langchain` | Core framework, menyediakan PromptTemplate dan Chain |
| `langchain-openai` | Menghubungkan LangChain dengan OpenAI |
| `python-dotenv` | Membaca API key dari file `.env` |
