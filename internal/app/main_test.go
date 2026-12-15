package app

import (
	"os"
	"testing"
	"time"

	"golang.org/x/crypto/bcrypt"
)

var shippedPasswordCost, shippedStreamRecheck = passwordCost, streamRecheck

func TestMain(m *testing.M) {
	passwordCost = bcrypt.MinCost
	streamRecheck = 50 * time.Millisecond
	os.Exit(m.Run())
}

func useShippedStreamRecheck(t *testing.T) {
	previous := streamRecheck
	streamRecheck = shippedStreamRecheck
	t.Cleanup(func() { streamRecheck = previous })
}

func TestShippedSecurityTimingsMatchTheContract(t *testing.T) {
	if shippedPasswordCost != 12 {
		t.Fatalf("passphrase hash cost %d, want 12", shippedPasswordCost)
	}
	if shippedStreamRecheck != 5*time.Second {
		t.Fatalf("streams recheck access every %s, want 5s", shippedStreamRecheck)
	}
}

func TestPassphraseIsHashedAtTheConfiguredCost(t *testing.T) {
	svc, err := New(nil, "synthetic owner passphrase", "client-test", "")
	if err != nil {
		t.Fatal(err)
	}
	cost, err := bcrypt.Cost(svc.password)
	if err != nil || cost != passwordCost {
		t.Fatalf("hashed at cost %d (%v), want %d", cost, err, passwordCost)
	}
}
