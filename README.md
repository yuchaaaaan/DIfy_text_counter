# Text Counter Plugin

**Author:** your-name  
**Version:** 0.0.1  
**Type:** Tool Plugin

## 📝 Description

Text Counter is a powerful Dify plugin that provides detailed character analysis for any text input. It counts total characters, words, lines, and provides a breakdown of Japanese character types (hiragana, katakana, kanji, alphabets, and numbers).

## ✨ Features

- **Total Character Count**: Count all characters including spaces
- **Character Count (No Spaces)**: Count characters excluding spaces, newlines, and tabs
- **Word Count**: Count the number of words in the text
- **Line Count**: Count the number of lines
- **Japanese Character Breakdown**:
  - ひらがな (Hiragana)
  - カタカナ (Katakana)
  - 漢字 (Kanji)
  - English Alphabets (a-z, A-Z)
  - Numbers (0-9)

## 🚀 Usage

### In Dify Applications

1. Install the Text Counter plugin from the Dify Marketplace or upload the `.difypkg` file
2. Add the "Text Counter" tool to your workflow or agent
3. Connect the text input parameter
4. The tool will output a detailed character count report

### Example Output

```
文字数カウント結果:
━━━━━━━━━━━━━━━━━━━━
総文字数: 50文字
総文字数（スペース除く）: 42文字
単語数: 8
行数: 3

【日本語文字種別】
ひらがな: 15文字
カタカナ: 8文字
漢字: 12文字
英字: 5文字
数字: 2文字
━━━━━━━━━━━━━━━━━━━━
```

## 📋 Use Cases

- **Content Creation**: Monitor article length and character distribution
- **Translation Quality Check**: Verify character type distribution in Japanese text
- **Writing Analysis**: Analyze text composition and balance
- **Form Validation**: Check text length before submission
- **SEO Optimization**: Monitor character counts for meta descriptions and titles

## 🔧 Technical Details

- **Language**: Python 3.12+
- **Dependencies**: Standard library only (no external APIs required)
- **Authentication**: None required
- **Storage**: No persistent storage needed

## 📦 Installation

### From Dify Marketplace
1. Go to Dify Plugin Marketplace
2. Search for "Text Counter"
3. Click "Install"

### From Package File
1. Download the `text_counter.difypkg` file
2. Go to Dify → Plugins → Install from file
3. Upload the package file

### For Development
```bash
# Clone or create the plugin
dify plugin init

# Install dependencies
cd text_counter
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run in development mode
python -m main
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## 📄 License

This plugin is released under the MIT License.

## 🔗 Links

- [Dify Official Website](https://dify.ai/)
- [Dify Plugin Documentation](https://docs.dify.ai/plugins)
- [Report Issues](https://github.com/your-repo/text-counter-plugin/issues)

---

**Note**: This plugin processes text locally and does not send any data to external servers.
