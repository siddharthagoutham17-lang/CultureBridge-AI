# 🌍 CultureBridge AI

## AI-Powered Cross-Cultural Communication Assistant

CultureBridge AI is an AI-powered communication assistant that helps users adapt their messages for different cultural contexts.

The system analyzes a user's message based on:

- Target culture
- Relationship with the recipient
- Communication type
- Desired formality

It then identifies potential cultural communication risks and generates a culturally appropriate version of the message.

---

## 🎯 Objectives

The main objectives of CultureBridge AI are:

1. Identify potential cross-cultural communication risks.
2. Adapt messages according to cultural communication styles.
3. Improve politeness and professionalism.
4. Maintain the original meaning of the message.
5. Provide cultural explanations for the changes.
6. Help users communicate effectively across different cultures.

---

## ✨ Features

### 1. Message Input

Users can enter any message that they want to adapt.

Example:

> Can we discuss this tomorrow?

### 2. Cultural Context

Users can select:

- Target Country
- Relationship
- Communication Type
- Formality

### 3. Cultural Risk Analysis

The system provides:

- Risk Level
- Risk Score
- Explanation of possible cultural misunderstandings

### 4. Cultural Adaptation

The AI rewrites the message according to the selected cultural context.

### 5. Communication Scores

The adapted message is evaluated using:

- Politeness
- Professionalism
- Cultural Match
- Formality

### 6. Cultural Explanation

The system explains why the message was modified.

### 7. Country Profile

The application displays cultural communication characteristics for the selected country.

### 8. Copy Adapted Message

Users can copy the final adapted message directly.

---

# 🏗️ System Architecture

```text
                    ┌─────────────────────┐
                    │      User           │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   React Frontend    │
                    │      Vite + UI      │
                    └──────────┬──────────┘
                               │
                               │ HTTP POST
                               ▼
                    ┌─────────────────────┐
                    │    FastAPI Backend  │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ Country Profile     │
                    │ Service              │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │     Gemini AI       │
                    │   Cultural Analysis │
                    └──────────┬──────────┘
                               │
                               ▼
              ┌─────────────────────────────────┐
              │ Risk + Adaptation + Scores +    │
              │ Explanation + Cultural Profile  │
              └────────────────┬────────────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   React Results UI  │
                    └─────────────────────┘