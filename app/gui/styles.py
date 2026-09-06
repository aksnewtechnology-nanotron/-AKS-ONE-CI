# Copyright © 2026 AKS ONE CI
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""
Dark Technological Theme Stylesheet for A.K.S ULTIMATE BOX.
Identity Colors:
- Background: Black/Dark Grey (#1A1A1A, #121212)
- Accent: Technological Neon Green (#00FF66, #00CC55)
- Panels/Sidebar: Metallic Dark Grey (#2B2B2B, #333333)
- Text: White (#FFFFFF) & Light Grey (#CCCCCC)
"""

DARK_TECH_STYLESHEET = """
QMainWindow {
    background-color: #121212;
    color: #FFFFFF;
    font-family: 'Segoe UI', 'Inter', 'Helvetica Neue', sans-serif;
}

QWidget {
    background-color: #121212;
    color: #FFFFFF;
}

/* Header Top Bar */
#HeaderBar {
    background-color: #1A1A1A;
    border-bottom: 2px solid #00FF66;
    min-height: 60px;
    padding: 5px 15px;
}

#AppTitle {
    font-size: 20px;
    font-weight: bold;
    color: #00FF66;
    letter-spacing: 1px;
}

#AppSubtitle {
    font-size: 11px;
    color: #888888;
}

/* Navigation Sidebar */
#Sidebar {
    background-color: #1E1E1E;
    border-right: 1px solid #2B2B2B;
    min-width: 220px;
    max-width: 240px;
}

#NavButton {
    background-color: transparent;
    color: #CCCCCC;
    border: none;
    text-align: left;
    padding: 12px 20px;
    font-size: 14px;
    font-weight: 500;
    border-left: 4px solid transparent;
}

#NavButton:hover {
    background-color: #2B2B2B;
    color: #00FF66;
}

#NavButton:checked, #NavButton[active="true"] {
    background-color: #262626;
    color: #00FF66;
    border-left: 4px solid #00FF66;
    font-weight: bold;
}

/* Cards and Panels */
.QFrame, #Card {
    background-color: #1E1E1E;
    border: 1px solid #2B2B2B;
    border-radius: 8px;
    padding: 15px;
}

.QFrame:hover {
    border-color: #00FF66;
}

/* Buttons */
QPushButton {
    background-color: #2B2B2B;
    color: #FFFFFF;
    border: 1px solid #00FF66;
    border-radius: 5px;
    padding: 8px 16px;
    font-size: 13px;
    font-weight: 600;
}

QPushButton:hover {
    background-color: #00FF66;
    color: #121212;
}

QPushButton:pressed {
    background-color: #00CC55;
    color: #121212;
}

/* Status Indicators */
.StatusOk {
    color: #00FF66;
    font-weight: bold;
}

.StatusWarning {
    color: #FFCC00;
    font-weight: bold;
}

.StatusError {
    color: #FF3333;
    font-weight: bold;
}

/* Tables and Inputs */
QTableWidget, QTreeWidget, QTextEdit, QLineEdit {
    background-color: #1E1E1E;
    color: #FFFFFF;
    border: 1px solid #333333;
    border-radius: 4px;
    padding: 5px;
    gridline-color: #2B2B2B;
}

QHeaderView::section {
    background-color: #2B2B2B;
    color: #00FF66;
    padding: 6px;
    border: 1px solid #1E1E1E;
    font-weight: bold;
}

/* Status Bar */
QStatusBar {
    background-color: #1A1A1A;
    color: #888888;
    border-top: 1px solid #2B2B2B;
}
"""
