document.addEventListener('DOMContentLoaded', () => {
  const cells = document.querySelectorAll('.cell');
  const status = document.getElementById('status');
  const resetBtn = document.getElementById('reset');
  const newGameBtn = document.getElementById('newGame');

  let playerScore = 0;
  let aiScore = 0;
  let drawScore = 0;

  function updateBoard(board) {
    cells.forEach((cell, idx) => {
      cell.textContent = (board[idx] === ' ') ? '' : board[idx];
      cell.classList.remove('X', 'O');
      if (board[idx] === 'X') cell.classList.add('X');
      if (board[idx] === 'O') cell.classList.add('O');
    });
  }

  function disableBoard() {
    cells.forEach(c => c.classList.add('disabled'));
  }
  function enableBoard() {
    cells.forEach(c => c.classList.remove('disabled'));
  }

  function updateScores() {
    document.getElementById('playerScore').textContent = playerScore;
    document.getElementById('aiScore').textContent = aiScore;
    document.getElementById('drawScore').textContent = drawScore;
  }

  async function sendMove(pos) {
    try {
      const resp = await fetch('/move', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ position: pos })
      });
      const data = await resp.json();
      if (!data.success) {
        status.textContent = data.message || 'Invalid move';
        return;
      }
      updateBoard(data.board);
      if (data.winner) {
        if (data.winner === 'draw') {
          status.textContent = 'Game ended in a draw.';
          drawScore++;
        } else if (data.winner === 'X') {
          status.textContent = 'You win!';
          playerScore++;
        } else if (data.winner === 'O') {
          status.textContent = 'AI wins!';
          aiScore++;
        }

        updateScores();
        disableBoard();
      } else {
        status.textContent = 'Your move';
      }
    } catch (err) {
      status.textContent = 'Error communicating with server';
      console.error(err);
    }
  }

  cells.forEach(cell => {
    cell.addEventListener('click', (e) => {
      const idx = parseInt(e.currentTarget.dataset.index, 10);
      sendMove(idx);
    });
  });

  resetBtn.addEventListener('click', async () => {
    await fetch('/reset', { method: 'POST' });
    const resp = await fetch('/state');
    const data = await resp.json();
    updateBoard(data.board);
    status.textContent = 'Board reset. Your move';
    enableBoard();

    playerScore = aiScore = drawScore = 0;
    updateScores();
  });

  newGameBtn.addEventListener('click', async () => {
    await fetch('/reset', { method: 'POST' });
    const resp = await fetch('/state');
    const data = await resp.json();
    updateBoard(data.board);
    status.textContent = 'New game started. Your move';
    enableBoard();
  });

  // initialize
  (async () => {
    const resp = await fetch('/state');
    const data = await resp.json();
    updateBoard(data.board);
    status.textContent = 'Your move';
  })();
});
