import React, { useState } from 'react';
import { createRoot } from 'react-dom/client';

/*
    題目來源: Coderbyte
    我們提供了一段簡單的 React 樣板程式碼。你的目標是修改這個元件，使其能夠正確地切換按鈕狀態，在「ON」與「OFF」之間轉換。
    當按鈕處於 ON 狀態並被點擊時，它應該切換為 OFF 狀態，按鈕內的文字也應從 "ON" 變成 "OFF"；反之亦然。
    請在這題中使用 component state（元件狀態）來實作。
    你可以自由新增 class 與樣式，但請保持既有的 component ID 與 class 不變。
*/

function Toggle() {
  const [buttonState, setButtonState] = useState("ON");

  function handleClick() {
    // todo
    if (buttonState === "ON") {
      setButtonState("OFF")
    } else {
      setButtonState("ON")
    }
    
  }
  
  return (
    <button onClick={handleClick}>{buttonState}</button>
  );
}

const container = document.getElementById('root');
const root = createRoot(container);
root.render(<Toggle />);