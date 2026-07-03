# chmod-calc

Convert between chmod octal (numeric) and symbolic (rwx) file permissions. Instantly.

## Install

```bash
chmod +x chmod-calc.py
```

## Usage

```bash
# Octal to symbolic
$ python chmod-calc.py 755
755 → rwxr-xr-x

# Symbolic to octal
$ python chmod-calc.py rwxr-xr-x
rwxr-xr-x → 755

# Show breakdown
$ python chmod-calc.py 755 --explain
755 → rwxr-xr-x

  Owner:  rwx  (7 = 4+2+1)
  Group:  r-x  (5 = 4+0+1)
  Other:  r-x  (5 = 4+0+1)

# Batch mode
$ python chmod-calc.py 644 755 777 600
644 → rw-r--r--
755 → rwxr-xr-x
777 → rwxrwxrwx
600 → rw-------

# List common presets
$ python chmod-calc.py --presets
  600  rw-------    Private files (SSH keys, etc.)
  644  rw-r--r--    Regular files
  755  rwxr-xr-x    Executables, directories
  700  rwx------    Private directories
  777  rwxrwxrwx    World-writable (dangerous!)
```

## Why?

Every developer googles "chmod 755 meaning" at least once a month. No more.

## License

MIT
