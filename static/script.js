const dropzone = document.getElementById('dropzone');
const fileInput = document.getElementById('fileInput');
const fileListEl = document.getElementById('fileList');
const rankBtn = document.getElementById('rankBtn');
const errorBox = document.getElementById('errorBox');
const resultsContainer = document.getElementById('resultsContainer');
const resultCount = document.getElementById('resultCount');

let selectedFiles = [];

dropzone.addEventListener('click', () => fileInput.click());
dropzone.addEventListener('dragover', (e) => { e.preventDefault(); dropzone.classList.add('drag'); });
dropzone.addEventListener('dragleave', () => dropzone.classList.remove('drag'));
dropzone.addEventListener('drop', (e) => {
  e.preventDefault();
  dropzone.classList.remove('drag');
  addFiles(e.dataTransfer.files);
});
fileInput.addEventListener('change', (e) => addFiles(e.target.files));

function addFiles(fileArray){
  Array.from(fileArray).forEach(f => {
    const ext = f.name.split('.').pop().toLowerCase();
    if(['pdf','docx','txt'].includes(ext)){
      selectedFiles.push(f);
    }
  });
  renderFileList();
}

function renderFileList(){
  fileListEl.innerHTML = '';
  selectedFiles.forEach((f, idx) => {
    const chip = document.createElement('div');
    chip.className = 'file-chip';
    chip.innerHTML = `<span><i class="ti ti-file-text"></i>${f.name}</span>`;
    const btn = document.createElement('button');
    btn.innerHTML = '<i class="ti ti-x"></i>';
    btn.onclick = () => { selectedFiles.splice(idx, 1); renderFileList(); };
    chip.appendChild(btn);
    fileListEl.appendChild(chip);
  });
}

rankBtn.addEventListener('click', async () => {
  const jd = document.getElementById('jobDescription').value.trim();
  errorBox.style.display = 'none';

  if(!jd){
    showError('Add a job description first.');
    return;
  }
  if(selectedFiles.length === 0){
    showError('Add at least one resume.');
    return;
  }

  const formData = new FormData();
  formData.append('job_description', jd);
  selectedFiles.forEach(f => formData.append('resumes', f));

  rankBtn.disabled = true;
  resultsContainer.innerHTML = `<div class="loading"><div class="spinner"></div>Scoring candidates against the role...</div>`;

  try {
    const res = await fetch('/api/rank', { method: 'POST', body: formData });
    const data = await res.json();

    if(!res.ok){
      showError(data.error || 'Something went wrong.');
      resultsContainer.innerHTML = `<div class="empty-state"><i class="ti ti-clipboard-list"></i><p>Add a job description and resumes, then rank candidates to see results here.</p></div>`;
      return;
    }

    renderResults(data.candidates, data.errors);
  } catch (err) {
    showError('Could not reach the server. Please try again.');
  } finally {
    rankBtn.disabled = false;
  }
});

function showError(msg){
  errorBox.textContent = msg;
  errorBox.style.display = 'block';
}

function renderResults(candidates, errors){
  resultCount.textContent = candidates.length + (candidates.length === 1 ? ' candidate' : ' candidates');
  resultsContainer.innerHTML = '';

  if(errors && errors.length){
    const box = document.createElement('div');
    box.className = 'error-box';
    box.style.marginBottom = '14px';
    box.textContent = 'Skipped: ' + errors.join('; ');
    resultsContainer.appendChild(box);
  }

  candidates.forEach(c => {
    const card = document.createElement('div');
    card.className = 'card' + (c.rank === 1 ? ' top' : '');

    const matchedChips = c.matched_skills.slice(0, 8).map(s => `<span class="skill-chip matched">${s}</span>`).join('');
    const missingChips = c.missing_skills.slice(0, 6).map(s => `<span class="skill-chip missing">${s}</span>`).join('');

    card.innerHTML = `
      <div class="rank-seal">#${c.rank}</div>
      <div class="card-top">
        <div>
          <p class="name">${escapeHtml(c.name)}</p>
          <div class="contact">
            <span><i class="ti ti-mail"></i>${escapeHtml(c.email)}</span>
            <span><i class="ti ti-phone"></i>${escapeHtml(c.phone)}</span>
            <span><i class="ti ti-file"></i>${escapeHtml(c.filename)}</span>
          </div>
        </div>
        <div class="score-block">
          <div class="score-num">${c.final_score}</div>
          <div class="score-label">match score</div>
        </div>
      </div>
      <div class="meter">
        <div class="meter-track"><div class="meter-fill" style="width:${c.final_score}%;"></div></div>
      </div>
      <div class="sub-scores">
        <span>skill match: ${c.skill_score}%</span>
        <span>text similarity: ${c.similarity_score}%</span>
      </div>
      <div class="skills-row">${matchedChips}${missingChips}</div>
    `;
    resultsContainer.appendChild(card);
  });
}

function escapeHtml(str){
  const div = document.createElement('div');
  div.textContent = str;
  return div.innerHTML;
}
