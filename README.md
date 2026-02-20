<h1>🔐 8-bit SPN Block Cipher</h1>

<div>
    <span class="badge">Python</span>
    <span class="badge">Cryptography</span>
    <span class="badge">SPN</span>
    <span class="badge">Block Cipher</span>
    <span class="badge">Educational</span>
</div>

<hr>

<div class="card">
<h2>📌 Project Overview</h2>
<p>
This project implements an <strong>8-bit Substitution–Permutation Network (SPN)</strong> block cipher 
designed for educational purposes in a Security course.
</p>

<p>
The cipher demonstrates core cryptographic principles:
</p>
<ul>
<li>Confusion (via S-Box)</li>
<li>Diffusion (via P-Box)</li>
<li>Round key addition</li>
<li>Key scheduling</li>
</ul>
</div>

<div class="card">
<h2>🏗 Cipher Architecture</h2>

<p><strong>Block size:</strong> 8 bits</p>
<p><strong>Rounds:</strong> 8 + final whitening</p>
<p><strong>Structure:</strong> SPN (Substitution–Permutation Network)</p>

<h3>Encryption Flow</h3>
<code>PT → K0 → S → P → K1 → S → P → ... → K8 → CT</code>

<h3>Decryption Flow</h3>
<code>CT → K8 → P⁻¹ → S⁻¹ → ... → K0 → PT</code>

</div>

<div class="card">
<h2>🧩 S-Box (Non-linear Layer)</h2>

<p>
Each round applies a 4-bit substitution independently on high and low nibbles.
</p>

<code>
SBOX = [7,9,5,6,14,10,12,8,1,2,13,15,4,11,0,3]
</code>

<p>
The inverse S-Box is computed automatically to support decryption.
</p>
</div>

<div class="card">
<h2>🔄 P-Box (Diffusion Layer)</h2>

<p>
Bit-level permutation ensures that a single bit change spreads across 
multiple bit positions in subsequent rounds.
</p>

<code>
PBOX = [1,4,5,6,3,7,2,0]
</code>

<p>
This provides diffusion and increases resistance against simple attacks.
</p>
</div>

<div class="card">
<h2>🔑 Key Schedule</h2>

<p>
The round keys are generated using a simple modular increment:
</p>

<code>
k[i] = (master_key + i) % 256
</code>

<p>
Total keys: 9 (K0 → K8)
</p>

<p>
While simple, this structure illustrates key scheduling mechanics 
in block cipher design.
</p>
</div>

<div class="card">
<h2>⚙️ Encryption Algorithm (Per Byte)</h2>

<ol>
<li>XOR with round key</li>
<li>Apply S-Box to both nibbles</li>
<li>Apply P-Box permutation</li>
<li>Repeat for 8 rounds</li>
<li>Final whitening key XOR</li>
</ol>

<p>
Decryption applies inverse permutation, inverse substitution, 
and reversed key order.
</p>
</div>

<div class="card">
<h2>🖥 Interactive Mode</h2>

<p>Supports:</p>
<ul>
<li>Encrypt plaintext string</li>
<li>Decrypt hex byte sequence</li>
<li>Continuous CLI session</li>
</ul>

<h3>Example</h3>

<pre>
Mode (e=encrypt, d=decrypt, q=quit): e
Enter plaintext: secret
Cipher: 3F 1A 8D 2B 7E 4C

Mode: d
Enter ciphertext: 3F 1A 8D 2B 7E 4C
Plain: secret ✓
</pre>

</div>

<div class="card">
<h2>📚 Educational Purpose</h2>

<p>
This cipher is NOT intended for production security.
It is designed to:
</p>

<ul>
<li>Demonstrate SPN design principles</li>
<li>Understand confusion & diffusion</li>
<li>Practice inverse transformations</li>
<li>Visualize round-based encryption</li>
</ul>

</div>

<div class="card">
<h2>🚀 Possible Extensions</h2>

<ul>
<li>Increase block size (16 or 32-bit)</li>
<li>Stronger key schedule design</li>
<li>Differential cryptanalysis testing</li>
<li>Linear cryptanalysis analysis</li>
<li>Add CBC or CTR mode</li>
</ul>

</div>

<hr>

<footer>
🔐 Security Course Project – 1404 (2025)<br>
Focus: Block Cipher Design & SPN Architecture
</footer>

</body>
</html>
